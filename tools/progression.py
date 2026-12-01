"""Item progression solver for the Skyblock datapack design.

Loads the vanilla 26.3 data (items, recipes, loot tables, tags, villager trades) from
misode/mcmeta and the hand-written progression definitions in
research/progression/*.toml, then computes for every vanilla item the earliest tier
at which it becomes obtainable on the main line and with optional routes.

Usage:
    python tools/progression.py                 # solve, print summary, write reports
    python tools/progression.py --fetch         # (re)download the vanilla data
    python tools/progression.py --item ITEM     # explain how ITEM is first obtained
    python tools/progression.py --unlock ID     # show what an unlock contributes
    python tools/progression.py --missing       # list unreachable items only
    python tools/progression.py --no-write      # do not rewrite report files
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import tomllib
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "tools" / ".cache"
DEFS = ROOT / "research" / "progression"
PACK = ROOT / "skyblock_datapack"
REPORT_MD = DEFS / "Coverage.md"
REPORT_CSV = DEFS / "coverage.csv"

MC_VERSION = "26.3"
MCMETA = f"https://raw.githubusercontent.com/misode/mcmeta/{MC_VERSION}-summary"
DOWNLOADS = {
    "registries.json": f"{MCMETA}/registries/data.min.json",
    "recipe.json": f"{MCMETA}/data/recipe/data.min.json",
    "loot_table.json": f"{MCMETA}/data/loot_table/data.min.json",
    "villager_trade.json": f"{MCMETA}/data/villager_trade/data.min.json",
    "trade_set.json": f"{MCMETA}/data/trade_set/data.min.json",
    "tag_item.json": f"{MCMETA}/data/tag/item/data.min.json",
    "tag_villager_trade.json": f"{MCMETA}/data/tag/villager_trade/data.min.json",
}

TIERS = {
    0: "Starter island",
    1: "Early Overworld",
    2: "Developed Overworld",
    3: "Advanced Overworld",
    4: "Nether",
    5: "End",
}
ROUTES = ("main", "optional")

STATIONS = {
    "minecraft:smelting": "furnace",
    "minecraft:blasting": "blast_furnace",
    "minecraft:smoking": "smoker",
    "minecraft:campfire_cooking": "campfire|soul_campfire",
    "minecraft:stonecutting": "stonecutter",
    "minecraft:smithing_transform": "smithing_table",
    "minecraft:brewing": "brewing_stand",
}
# Recipe types that never produce a new item id.
NO_NEW_ITEM = {
    "minecraft:crafting_special_bannerduplicate",
    "minecraft:crafting_special_bookcloning",
    "minecraft:crafting_special_mapextending",
    "minecraft:crafting_special_repairitem",
    "minecraft:crafting_special_shielddecoration",
    "minecraft:crafting_special_firework_star_fade",
    "minecraft:crafting_dye",
    "minecraft:smithing_trim",
}


# Loot functions that turn a plain book into an enchanted book.
ENCHANTING_FUNCTIONS = {"enchant_randomly", "enchant_with_levels", "set_enchantments"}


def strip(ns_id: str) -> str:
    return ns_id[len("minecraft:"):] if ns_id.startswith("minecraft:") else ns_id


# --------------------------------------------------------------------------- data


def fetch() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    for name, url in DOWNLOADS.items():
        print(f"downloading {url}")
        with urllib.request.urlopen(url) as resp:
            (CACHE / name).write_bytes(resp.read())


def load_json(name: str):
    path = CACHE / name
    if not path.exists():
        fetch()
    return json.loads(path.read_text(encoding="utf-8"))


class Vanilla:
    def __init__(self) -> None:
        reg = load_json("registries.json")
        self.items: list[str] = [i for i in reg["item"] if i != "air"]
        self.item_set = set(self.items)
        self.recipes: dict = load_json("recipe.json")
        self.loot: dict = load_json("loot_table.json")
        self.trades: dict = load_json("villager_trade.json")
        self.trade_sets: dict = load_json("trade_set.json")
        self.item_tags: dict = load_json("tag_item.json")
        self.trade_tags: dict = load_json("tag_villager_trade.json")
        self.overrides: list[str] = []
        self._overlay("loot_table", self.loot)
        self._overlay("recipe", self.recipes)
        self._tag_cache: dict[str, frozenset[str]] = {}
        self._loot_cache: dict[str, frozenset[str]] = {}

    def _overlay(self, kind: str, target: dict) -> None:
        """Apply the project's own datapack files on top of the vanilla minecraft data."""
        base = PACK / "data" / "minecraft" / kind
        for path in sorted(base.rglob("*.json")):
            key = path.relative_to(base).with_suffix("").as_posix()
            target[key] = json.loads(path.read_text(encoding="utf-8"))
            self.overrides.append(f"{kind}/{key}")

    def item_tag(self, tag: str) -> frozenset[str]:
        tag = strip(tag.lstrip("#"))
        if tag not in self._tag_cache:
            out: set[str] = set()
            for v in self.item_tags.get(tag, {}).get("values", []):
                v = v["id"] if isinstance(v, dict) else v
                out |= self.item_tag(v) if v.startswith("#") else {strip(v)}
            self._tag_cache[tag] = frozenset(out)
        return self._tag_cache[tag]

    def ingredient(self, ing) -> frozenset[str]:
        """Resolve a recipe ingredient (id, #tag, list, or {item/tag}) to item ids."""
        if isinstance(ing, list):
            out: set[str] = set()
            for i in ing:
                out |= self.ingredient(i)
            return frozenset(out)
        if isinstance(ing, dict):
            ing = ing.get("item") or ing.get("tag") or ing.get("id") or ""
            if isinstance(ing, list):
                return self.ingredient(ing)
        if ing.startswith("#"):
            return self.item_tag(ing)
        return frozenset({strip(ing)})

    def loot_items(self, table: str) -> frozenset[str]:
        table = strip(table)
        if table not in self._loot_cache:
            self._loot_cache[table] = frozenset()  # recursion guard
            data = self.loot.get(table)
            out: set[str] = set()
            if data is not None:
                for pool in data.get("pools", []):
                    for entry in pool.get("entries", []):
                        out |= self._entry_items(entry)
            self._loot_cache[table] = frozenset(out)
        return self._loot_cache[table]

    def _entry_items(self, entry: dict) -> set[str]:
        t = strip(entry.get("type", ""))
        if t == "item":
            name = strip(entry["name"])
            if name == "book" and self._modifiers(entry) & ENCHANTING_FUNCTIONS:
                return {"enchanted_book"}
            return {name}
        if t == "tag":
            return set(self.item_tag(entry.get("name") or entry.get("items", "")))
        if t == "loot_table":
            value = entry.get("value")
            if isinstance(value, str):
                return set(self.loot_items(value))
            if isinstance(value, dict):
                out: set[str] = set()
                for pool in value.get("pools", []):
                    for e in pool.get("entries", []):
                        out |= self._entry_items(e)
                return out
            return set()
        out = set()
        for child in entry.get("children", []):
            out |= self._entry_items(child)
        return out

    @staticmethod
    def _modifiers(entry: dict) -> set[str]:
        out = set()
        for key in ("functions", "modifier"):
            mods = entry.get(key) or []
            for f in mods if isinstance(mods, list) else [mods]:
                if isinstance(f, dict):
                    out.add(strip(f.get("function") or f.get("type") or ""))
        return out

    def loot_tables_with_prefix(self, prefix: str) -> list[str]:
        return [k for k in self.loot if k == prefix or k.startswith(prefix + "/")]

    def trade_ids(self, ref: str) -> list[str]:
        ref = strip(ref)
        if ref.startswith("#"):
            out = []
            for v in self.trade_tags.get(strip(ref[1:]), {}).get("values", []):
                v = v["id"] if isinstance(v, dict) else v
                out += self.trade_ids(v)
            return out
        return [ref]

    def profession_trades(self, profession: str) -> list[str]:
        out = []
        for key, ts in self.trade_sets.items():
            if key.split("/")[0] == profession:
                out += self.trade_ids(ts["trades"])
        return out


# --------------------------------------------------------------------------- model


Req = frozenset  # one requirement group: any of these nodes satisfies it


@dataclass
class Rule:
    kind: str  # recipe | block | process | trade | unlock
    ident: str
    requires: list[Req]
    gives: set[str]
    unlock: str | None = None  # rule only active once this unlock fired


@dataclass
class Unlock:
    ident: str
    name: str
    tier: int
    route: str
    file: str
    note: str = ""
    method: str = ""
    summary: str = ""
    after: list[str] = field(default_factory=list)
    build: list[Req] = field(default_factory=list)
    build_raw: list[str] = field(default_factory=list)
    gives: set[str] = field(default_factory=set)


class Model:
    def __init__(self, vanilla: Vanilla) -> None:
        self.v = vanilla
        self.unlocks: dict[str, Unlock] = {}
        self.rules: list[Rule] = []
        self.excluded: dict[str, str] = {}
        self.placement: dict[str, str] = {}
        self.ignore_loot: dict[str, set[str]] = {}
        self.errors: list[str] = []
        self.warnings: list[str] = []

    # -- parsing helpers
    def node(self, raw: str, where: str) -> set[str]:
        raw = raw.strip()
        if raw.startswith(("mob:", "unlock:")):
            return {raw}
        if raw.startswith("once:"):
            if strip(raw[5:]) not in self.v.item_set:
                self.errors.append(f"{where}: unknown item in '{raw}'")
            return {"once:" + strip(raw[5:])}
        if raw.startswith("#"):
            items = set(self.v.item_tag(raw))
            if not items:
                self.errors.append(f"{where}: unknown or empty item tag {raw}")
            return items
        item = strip(raw)
        if item not in self.v.item_set:
            self.errors.append(f"{where}: unknown item '{raw}'")
        return {item}

    def req(self, raw: str, where: str) -> Req:
        out: set[str] = set()
        for alt in raw.split("|"):
            out |= self.node(alt, where)
        return Req(out)

    def gives(self, raws, where: str) -> set[str]:
        out: set[str] = set()
        for raw in raws:
            out |= self.node(raw, where)
        return out

    def loot(self, tables, where: str) -> set[str]:
        out: set[str] = set()
        for t in tables:
            t = strip(t)
            if t not in self.v.loot:
                self.errors.append(f"{where}: unknown loot table '{t}'")
                continue
            out |= self.loot_items(t)
        return out

    def loot_items(self, table: str) -> set[str]:
        return set(self.v.loot_items(table)) - self.ignore_loot.get(strip(table), set())

    def mob_items(self, mob: str) -> set[str]:
        out: set[str] = set()
        for prefix in (f"entities/{mob}", f"shearing/{mob}", f"brush/{mob}"):
            for t in self.v.loot_tables_with_prefix(prefix):
                out |= self.loot_items(t)
        return out

    def trade_rules(self, profession: str, unlock: str, where: str) -> None:
        ids = self.v.profession_trades(profession)
        if not ids:
            self.errors.append(f"{where}: unknown villager profession '{profession}'")
        for tid in ids:
            t = self.v.trades.get(tid)
            if not t:
                continue
            requires = [Req({f"mob:villager"})]
            for key in ("wants", "additional_wants"):
                if key in t:
                    requires.append(Req({strip(t[key]["id"])}))
            self.rules.append(
                Rule("trade", f"{profession}:{tid}", requires, {strip(t["gives"]["id"])}, unlock)
            )

    # -- loading
    def load_defs(self) -> None:
        files = sorted(DEFS.glob("*.toml"))
        if not files:
            self.errors.append(f"no definition files in {DEFS}")
        loaded = []
        for path in files:
            with path.open("rb") as fh:
                loaded.append((path, tomllib.load(fh)))
        for path, data in loaded:
            for table, items in data.get("ignore_loot", {}).items():
                if strip(table) not in self.v.loot:
                    self.errors.append(f"{path.name}: ignore_loot unknown table '{table}'")
                self.ignore_loot.setdefault(strip(table), set()).update(strip(i) for i in items)
        for path, data in loaded:
            name = path.name
            for k, v in data.get("placement", {}).items():
                self.placement[strip(k)] = strip(v)
            for ex in data.get("exclude", []):
                for item in ex.get("items", []):
                    item = strip(item)
                    if item not in self.v.item_set:
                        self.errors.append(f"{name}: excluded unknown item '{item}'")
                    self.excluded[item] = ex.get("reason", "")
            for u in data.get("unlock", []):
                self._load_unlock(u, name)
            for p in data.get("process", []):
                self._load_process(p, name)
        for u in self.unlocks.values():
            for a in u.after:
                if a not in self.unlocks:
                    self.errors.append(f"{u.file}: unlock '{u.ident}' is after unknown unlock '{a}'")
        removed: set[str] = set()
        for path, data in loaded:
            for tid in data.get("remove_trades", []):
                tid = strip(tid)
                if tid not in self.v.trades:
                    self.errors.append(f"{path.name}: remove_trades unknown trade '{tid}'")
                removed.add(tid)
        self.removed_trades = removed
        self.rules = [r for r in self.rules
                      if not (r.kind == "trade" and r.ident.split(":", 1)[1] in removed)]
        for r in self.rules:
            if r.unlock and r.unlock not in self.unlocks:
                self.errors.append(f"process '{r.ident}' references unknown unlock '{r.unlock}'")
            for group in r.requires:
                for n in group:
                    if n.startswith("unlock:") and n[7:] not in self.unlocks:
                        self.errors.append(f"rule '{r.ident}' requires unknown {n}")

    def _load_unlock(self, u: dict, file: str) -> None:
        ident = u.get("id")
        where = f"{file}:unlock {ident}"
        if not ident:
            self.errors.append(f"{file}: unlock without id")
            return
        if ident in self.unlocks:
            self.errors.append(f"{where}: duplicate unlock id (also in {self.unlocks[ident].file})")
            return
        tier = u.get("tier")
        route = u.get("route", "main")
        if tier not in TIERS:
            self.errors.append(f"{where}: tier must be one of {list(TIERS)}")
            tier = 5
        if route not in ROUTES:
            self.errors.append(f"{where}: route must be main or optional")
            route = "optional"
        unlock = Unlock(
            ident=ident,
            name=u.get("name", ident),
            tier=tier,
            route=route,
            file=file,
            note=u.get("note", ""),
            method=u.get("method", ""),
            summary=u.get("summary", ""),
            after=list(u.get("after", [])),
        )
        unlock.build_raw = list(u.get("build", []))
        unlock.build = [self.req(r, where) for r in unlock.build_raw]
        gives = self.gives(u.get("gives", []), where)
        gives |= {"once:" + strip(i) for i in u.get("once", [])}
        for i in u.get("once", []):
            self.node(i, where)
        gives |= self.loot(u.get("loot", []), where)
        for mob in u.get("mobs", []):
            gives.add(f"mob:{mob}")
        gives.add(f"unlock:{ident}")
        unlock.gives = gives
        self.unlocks[ident] = unlock
        for prof in u.get("trades", []):
            self.trade_rules(prof, ident, where)

    def _load_process(self, p: dict, file: str) -> None:
        ident = p.get("id", "?")
        where = f"{file}:process {ident}"
        requires = [self.req(r, where) for r in p.get("requires", [])]
        gives = self.gives(p.get("gives", []), where)
        gives |= self.loot(p.get("loot", []), where)
        for mob in p.get("mobs", []):
            gives.add(f"mob:{mob}")
        if not gives:
            self.warnings.append(f"{where}: gives nothing")
        self.rules.append(Rule("process", ident, requires, gives, p.get("unlock")))

    def build_vanilla_rules(self) -> None:
        v = self.v
        for rid, r in v.recipes.items():
            t = r["type"]
            if t in NO_NEW_ITEM:
                continue
            requires: list[Req] = []
            result = r.get("result", {}).get("id") or r.get("output", {}).get("id")
            if t == "minecraft:crafting_shaped":
                requires = [Req(v.ingredient(x)) for x in r["key"].values()]
                if len(r["pattern"]) > 2 or any(len(row) > 2 for row in r["pattern"]):
                    requires.append(Req({"crafting_table"}))
            elif t == "minecraft:crafting_shapeless":
                requires = [Req(v.ingredient(x)) for x in r["ingredients"]]
                if len(r["ingredients"]) > 4:
                    requires.append(Req({"crafting_table"}))
            elif t in ("minecraft:smelting", "minecraft:blasting", "minecraft:smoking",
                       "minecraft:campfire_cooking", "minecraft:stonecutting"):
                requires = [Req(v.ingredient(r["ingredient"]))]
            elif t == "minecraft:smithing_transform":
                requires = [Req(v.ingredient(r[k])) for k in ("template", "base", "addition")]
            elif t == "minecraft:crafting_transmute":
                requires = [Req(v.ingredient(r["input"])), Req(v.ingredient(r["material"]))]
            elif t == "minecraft:brewing":
                requires = [Req(v.ingredient(r["input"])), Req(v.ingredient(r["reagent"]))]
            elif t == "minecraft:crafting_special_firework_rocket":
                requires = [Req(v.ingredient(r["fuel"])), Req(v.ingredient(r["shell"]))]
            elif t == "minecraft:crafting_special_firework_star":
                requires = [Req(v.ingredient(r["fuel"])), Req(v.ingredient(r["dye"]))]
            elif t == "minecraft:crafting_decorated_pot":
                requires = [Req(v.ingredient(r["front"]))]
            elif t == "minecraft:crafting_imbue":
                requires = [Req(v.ingredient(r["material"])), Req(v.ingredient(r["source"]))]
            else:
                self.warnings.append(f"unhandled recipe type {t} ({rid})")
                continue
            if t in STATIONS:
                requires.append(Req(STATIONS[t].split("|")))
            if result:
                self.rules.append(Rule("recipe", rid, requires, {strip(result)}))
        # Placing a block item and breaking it again yields its block loot.
        for item in v.items:
            block = self.placement.get(item, item)
            table = f"blocks/{block}"
            if table in v.loot:
                gives = self.loot_items(table) - {item}
                if gives:
                    self.rules.append(Rule("block", f"break {block}", [Req({item})], gives))

    def add_mob_rules(self) -> None:
        mobs: set[str] = set()
        for u in self.unlocks.values():
            mobs |= {g[4:] for g in u.gives if g.startswith("mob:")}
        for r in self.rules:
            mobs |= {g[4:] for g in r.gives if g.startswith("mob:")}
            for group in r.requires:
                mobs |= {n[4:] for n in group if n.startswith("mob:")}
        for mob in sorted(mobs):
            items = self.mob_items(mob)
            if items:
                self.rules.append(Rule("mob", f"kill/shear {mob}", [Req({f"mob:{mob}"})], items))


# --------------------------------------------------------------------------- solver


@dataclass
class Solution:
    have: set[str]
    source: dict[str, tuple[str, str, list[str]]]  # node -> (kind, ident, inputs)
    fired: list[str]
    blocked: dict[str, list[str]]  # unlock -> unmet requirements


def solve(model: Model, max_tier: int, routes: tuple[str, ...], skip: str | None = None) -> Solution:
    have: set[str] = set()
    source: dict[str, tuple[str, str, list[str]]] = {}
    fired: list[str] = []
    active = [u for u in model.unlocks.values()
              if u.tier <= max_tier and u.route in routes and u.ident != skip]
    active.sort(key=lambda u: (u.tier, ROUTES.index(u.route)))
    pending_rules = list(model.rules)

    def satisfied(groups: list[Req]) -> list[str] | None:
        used = []
        for g in groups:
            hit = next((n for n in sorted(g) if n in have), None)
            if hit is None:
                return None
            used.append(hit)
        return used

    def add(nodes: set[str], kind: str, ident: str, used: list[str]) -> bool:
        changed = False
        for n in nodes:
            if n not in have:
                have.add(n)
                source[n] = (kind, ident, used)
                changed = True
        return changed

    changed = True
    while changed:
        changed = False
        for u in active:
            if u.ident in fired:
                continue
            if not all(a in fired for a in u.after):
                continue
            used = satisfied(u.build)
            if used is None:
                continue
            fired.append(u.ident)
            add(u.gives, "unlock", u.ident, used)
            changed = True
        remaining = []
        for r in pending_rules:
            if r.unlock and r.unlock not in fired:
                remaining.append(r)
                continue
            used = satisfied(r.requires)
            if used is None:
                remaining.append(r)
                continue
            if r.unlock:
                used = used + [f"unlock:{r.unlock}"]
            if add(r.gives, r.kind, r.ident, used):
                changed = True
        pending_rules = remaining

    blocked = {}
    for u in active:
        if u.ident not in fired:
            missing = [f"after:{a}" for a in u.after if a not in fired]
            missing += [raw for raw, g in zip(u.build_raw, u.build) if not (g & have)]
            blocked[u.ident] = missing
    return Solution(have, source, fired, blocked)


# --------------------------------------------------------------------------- reports


class Analysis:
    def __init__(self, model: Model) -> None:
        self.m = model
        self.main = {t: solve(model, t, ("main",)) for t in TIERS}
        self.full = {t: solve(model, t, ROUTES) for t in TIERS}

    def first_tier(self, node: str, sols: dict[int, Solution]) -> int | None:
        return next((t for t in TIERS if node in sols[t].have), None)

    def item_rows(self) -> list[dict]:
        rows = []
        for item in self.m.v.items:
            main_t = self.first_tier(item, self.main)
            full_t = self.first_tier(item, self.full)
            if item in self.m.excluded:
                status = "excluded"
            elif main_t is not None:
                status = "main"
            elif full_t is not None:
                status = "optional"
            else:
                status = "unreachable"
            src = self.full[full_t].source[item] if full_t is not None else None
            msrc = self.main[main_t].source[item] if main_t is not None else None
            rows.append({
                "item": item,
                "status": status,
                "tier": "" if full_t is None else full_t,
                "source": f"{src[0]}:{src[1]}" if src else "",
                "main_tier": "" if main_t is None else main_t,
                "main_source": f"{msrc[0]}:{msrc[1]}" if msrc else "",
                "unlock": self.origin_unlock(item, full_t) or "",
                "note": self.m.excluded.get(item, ""),
            })
        return rows

    def unlock_leaves(self, node: str, tier: int | None,
                      sols: dict[int, Solution] | None = None) -> set[str]:
        """All unlocks reached in the node's derivation (not descending through unlocks)."""
        if tier is None:
            return set()
        sol = (sols or self.full)[tier]
        seen: set[str] = set()
        found: set[str] = set()
        frontier = [node]
        while frontier:
            n = frontier.pop()
            if n in seen or n not in sol.source:
                continue
            seen.add(n)
            kind, ident, used = sol.source[n]
            if kind == "unlock":
                found.add(ident)
                continue
            frontier += used
        return found

    def origin_unlock(self, node: str, tier: int | None,
                      sols: dict[int, Solution] | None = None) -> str | None:
        """The gating unlock for a node: the last-completed unlock in its derivation."""
        if tier is None:
            return None
        order = {u: i for i, u in enumerate((sols or self.full)[tier].fired)}
        found = self.unlock_leaves(node, tier, sols)
        return max(found, key=lambda u: order.get(u, -1), default=None)

    def dependencies(self) -> dict[str, set[str]]:
        """Unlocks each unlock depends on: explicit `after` plus the unlocks that first
        provide the build materials it used."""
        deps: dict[str, set[str]] = {}
        for ident, u in self.m.unlocks.items():
            sols = self.main if u.route == "main" else self.full
            found = set(u.after)
            node = f"unlock:{ident}"
            tier = self.first_tier(node, sols)
            if tier is not None:
                for used in sols[tier].source[node][2]:
                    found |= self.unlock_leaves(used, self.first_tier(used, sols), sols)
            found.discard(ident)
            deps[ident] = found
        # Drop edges already implied transitively to keep the graph readable.
        def reach(start: str, skip: str) -> set[str]:
            seen, stack = set(), [d for d in deps[start] if d != skip]
            while stack:
                d = stack.pop()
                if d not in seen:
                    seen.add(d)
                    stack += deps.get(d, ())
            return seen
        return {i: {d for d in ds if d not in reach(i, d)} for i, ds in deps.items()}

    def mermaid(self) -> list[str]:
        deps = self.dependencies()
        lines = ["```mermaid", "flowchart LR"]
        for t, name in TIERS.items():
            members = sorted((u for u in self.m.unlocks.values() if u.tier == t),
                             key=lambda u: (ROUTES.index(u.route), u.ident))
            if not members:
                continue
            lines.append(f'  subgraph T{t}["Tier {t}: {name}"]')
            for u in members:
                shape = f'["{u.name}"]' if u.route == "main" else f'("{u.name}")'
                lines.append(f"    u_{u.ident}{shape}")
            lines.append("  end")
        for ident in sorted(deps):
            u = self.m.unlocks[ident]
            for d in sorted(deps[ident]):
                arrow = "-->" if u.route == "main" and self.m.unlocks[d].route == "main" else "-.->"
                lines.append(f"  u_{d} {arrow} u_{ident}")
        lines.append("  classDef optional fill:#eee,stroke:#999,color:#333")
        opt = [u.ident for u in self.m.unlocks.values() if u.route == "optional"]
        if opt:
            lines.append(f"  class {','.join('u_' + o for o in sorted(opt))} optional")
        lines.append("```")
        return lines

    def explain(self, node: str, depth: int = 0, seen: set[str] | None = None,
                sols: dict[int, Solution] | None = None) -> list[str]:
        sols = sols or self.full
        seen = seen if seen is not None else set()
        tier = self.first_tier(node, sols)
        pad = "  " * depth
        if tier is None:
            return [f"{pad}{node}: NOT OBTAINABLE"]
        kind, ident, used = sols[tier].source[node]
        line = f"{pad}{node}  <- {kind} {ident} (tier {tier})"
        if node in seen:
            return [line + " ..."]
        seen.add(node)
        out = [line]
        if depth < 12:
            for u in dict.fromkeys(used):
                out += self.explain(u, depth + 1, seen, sols)
        return out

    def unlock_contribution(self) -> dict[str, dict]:
        full = self.full[max(TIERS)]
        reachable = {i for i in self.m.v.items if i in full.have}
        out = {}
        origins: dict[str, list[str]] = defaultdict(list)
        for item in self.m.v.items:
            t = self.first_tier(item, self.full)
            origin = self.origin_unlock(item, t)
            if origin:
                origins[origin].append(item)
        for ident, u in self.m.unlocks.items():
            without = solve(self.m, max(TIERS), ROUTES, skip=ident)
            exclusive = sorted(i for i in reachable if i not in without.have)
            out[ident] = {"exclusive": exclusive, "first": sorted(origins[ident])}
        return out


def write_reports(an: Analysis, rows: list[dict], contrib: dict[str, dict]) -> None:
    m = an.m
    with REPORT_CSV.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    counts = defaultdict(int)
    for r in rows:
        counts[r["status"]] += 1
    in_scope = len(rows) - counts["excluded"]
    covered = counts["main"] + counts["optional"]
    lines = [
        "# Item Coverage Report",
        "",
        "Generated by `python tools/progression.py` from the definitions in this folder",
        f"and the vanilla Minecraft {MC_VERSION} data. Do not edit by hand.",
        "",
        "## Summary",
        "",
        f"- Vanilla items: {len(rows)}",
        f"- Out of scope (creative-only, technical, or deliberately excluded): {counts['excluded']}",
        f"- In scope: {in_scope}",
        f"- Obtainable on the main line: {counts['main']} ({counts['main'] * 100 // max(in_scope, 1)}%)",
        f"- Obtainable only through optional routes: {counts['optional']}",
        f"- Total covered: {covered} ({covered * 100 // max(in_scope, 1)}%)",
        f"- Not yet obtainable: {counts['unreachable']}",
        "",
        "## Items by Tier",
        "",
        "| Tier | Name | New on main line | New with optional routes |",
        "| --- | --- | --- | --- |",
    ]
    for t, name in TIERS.items():
        nm = sum(1 for r in rows if r["status"] != "excluded" and r["main_tier"] == t)
        nf = sum(1 for r in rows if r["status"] != "excluded" and r["tier"] == t)
        lines.append(f"| {t} | {name} | {nm} | {nf} |")

    lines += ["", "## Unlock Graph", "",
              "Rectangles are main-line unlocks, rounded boxes are optional. Solid arrows",
              "connect main-line unlocks; an arrow means the target needs the source first,",
              "either explicitly (`after`) or because the source first provides a build material.",
              ""]
    lines += an.mermaid()

    lines += ["", "## Unlocks", "",
              "`First` counts items first obtainable through the unlock; `Exclusive` counts items",
              "that become unobtainable when the unlock is removed.", "",
              "| Tier | Route | Unlock | Fires | First | Exclusive | Note |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    final_main = an.main[max(TIERS)]
    final_full = an.full[max(TIERS)]
    for u in sorted(m.unlocks.values(), key=lambda u: (u.tier, ROUTES.index(u.route), u.ident)):
        sol = final_main if u.route == "main" else final_full
        fires = "yes" if u.ident in sol.fired else "**no**"
        note = f"[[{u.note}]]" if u.note else ""
        c = contrib[u.ident]
        lines.append(f"| {u.tier} | {u.route} | {u.name} (`{u.ident}`) | {fires} | "
                     f"{len(c['first'])} | {len(c['exclusive'])} | {note} |")

    problems = []
    for t in TIERS:
        for ident, miss in an.main[t].blocked.items():
            if m.unlocks[ident].tier == t and m.unlocks[ident].route == "main":
                problems.append(f"- main `{ident}` (tier {t}) cannot be built from main-line "
                                f"content: missing {', '.join(miss)}")
        for ident, miss in an.full[t].blocked.items():
            if m.unlocks[ident].tier == t and m.unlocks[ident].route == "optional":
                problems.append(f"- optional `{ident}` (tier {t}) cannot be built by its tier: "
                                f"missing {', '.join(miss)}")
    lines += ["", "## Progression Problems", ""]
    lines += problems or ["None."]

    lines += ["", "## Not Yet Obtainable", ""]
    missing = [r["item"] for r in rows if r["status"] == "unreachable"]
    lines += [", ".join(f"`{i}`" for i in missing) if missing else "None."]

    lines += ["", "## Optional-Only Items", "",
              "| Item | Tier | Unlock |", "| --- | --- | --- |"]
    for r in rows:
        if r["status"] == "optional":
            lines.append(f"| `{r['item']}` | {r['tier']} | {r['unlock']} |")

    lines += ["", "## Out of Scope", "", "| Item | Reason |", "| --- | --- |"]
    for r in rows:
        if r["status"] == "excluded":
            lines.append(f"| `{r['item']}` | {r['note']} |")
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fetch", action="store_true", help="redownload vanilla data")
    ap.add_argument("--item", action="append", default=[], help="explain how an item is obtained")
    ap.add_argument("--main", action="store_true", help="with --item: explain using main line only")
    ap.add_argument("--unlock", action="append", default=[], help="show an unlock's contribution")
    ap.add_argument("--missing", action="store_true", help="list unreachable items")
    ap.add_argument("--graph", action="store_true", help="print the unlock graph as Mermaid")
    ap.add_argument("--no-write", action="store_true", help="do not write report files")
    args = ap.parse_args()

    if args.fetch:
        fetch()
    model = Model(Vanilla())
    model.load_defs()
    model.build_vanilla_rules()
    model.add_mob_rules()
    for w in model.warnings:
        print(f"warning: {w}")
    for e in model.errors:
        print(f"ERROR: {e}")

    an = Analysis(model)
    rows = an.item_rows()

    for item in args.item:
        item = strip(item)
        print("\n".join(an.explain(item, sols=an.main if args.main else an.full)))
        print()
    if args.unlock:
        contrib = an.unlock_contribution()
        for ident in args.unlock:
            if ident not in contrib:
                print(f"unknown unlock {ident}")
                continue
            c = contrib[ident]
            print(f"{ident}: first={len(c['first'])} exclusive={len(c['exclusive'])}")
            print("  first:", " ".join(c["first"]))
            print("  exclusive:", " ".join(c["exclusive"]))
    if args.missing:
        print(" ".join(r["item"] for r in rows if r["status"] == "unreachable"))
    if args.graph:
        print("\n".join(an.mermaid()))

    counts = defaultdict(int)
    for r in rows:
        counts[r["status"]] += 1
    in_scope = len(rows) - counts["excluded"]
    print(f"items={len(rows)} excluded={counts['excluded']} main={counts['main']} "
          f"optional={counts['optional']} unreachable={counts['unreachable']} "
          f"coverage={(counts['main'] + counts['optional']) * 100 / max(in_scope, 1):.1f}%")
    for t in TIERS:
        for ident, miss in an.main[t].blocked.items():
            u = model.unlocks[ident]
            if u.tier == t and u.route == "main":
                print(f"PROBLEM: main unlock {ident} (tier {t}) blocked on main line: {miss}")
        for ident, miss in an.full[t].blocked.items():
            u = model.unlocks[ident]
            if u.tier == t and u.route == "optional":
                print(f"PROBLEM: optional unlock {ident} (tier {t}) blocked: {miss}")

    if not args.no_write and not args.item and not args.unlock:
        write_reports(an, rows, an.unlock_contribution())
        print(f"wrote {REPORT_MD.relative_to(ROOT)} and {REPORT_CSV.relative_to(ROOT)}")
    return 1 if model.errors else 0


if __name__ == "__main__":
    sys.exit(main())
