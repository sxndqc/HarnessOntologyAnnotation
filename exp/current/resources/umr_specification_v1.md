# UMR specification sheet

The labels and formal rules of Uniform Meaning Representation (UMR), Stage 1, with the names of the UMR 2.2
release data. It lists what may be written and in which form. It does not define the categories, say when
each applies, or give examples: that is in the full guidelines.

## 1. Form

- Sentence level: one rooted directed graph per sentence in PENMAN notation, `(variable / concept :relation child ...)`.
- Document level: lists of triples `(parent :relation child)` in three groups, `:temporal`, `:modal`, `:coref`.
- Variables: `s` + sentence number + a letter (+ a digit if needed): `s3p`, `s3p2`. Each defined once in the
  document. A node used a second time in its sentence is written as its variable alone.
- Inverse relation: any relation can be written `:<relation>-of` with parent and child exchanged (`:ARG0-of`).

## 2. Concepts

**Event concepts**: `<lemma>-NN`, NN the two-digit PropBank sense (English lemma; Chinese word as written).
A predicate with no PropBank entry: `<word>-00`.

**Other lexical concepts** (entities, properties, modifiers): the word itself (English lemma; Chinese word as written).

**Abstract predicates** and their numbered roles:

| concept | ARG1 | ARG2 | ARG3 | ARG4 |
|---|---|---|---|---|
| `have-91` | possessor | possessum | | |
| `belong-91` | possessum | possessor | | |
| `exist-91` | location | theme | | |
| `have-place-91` | theme | location | | |
| `have-mod-91` | theme | property | | |
| `have-role-91` | theme | reference point | category | category of ARG2 |
| `have-org-role-92` | theme | organization | title | job description |
| `have-rel-role-92` | theme | relative | theme's role | relative's role |
| `identity-91` | theme | equated referent | | |
| `have-quant-91` | theme | quantity | | |
| `have-degree-91` | theme | property | degree | compared-to |
| `include-91` | subset | superset | | |
| `rate-entity-91` | quantity | per unit | | |
| `be-temporally-at-91` | theme | time | | |
| `have-cause-91`, `have-condition-91`, `have-concession-91`, `have-purpose-91` | the event | its cause / condition / concession / purpose | | |
| `contrast-91`, `but-91`, `unexpected-co-occurrence-91`, `correlate-91` | first part | second part | | |

Any non-participant relation of section 3 can be written as a predicate `have-<relation>-91` (`have-manner-91`,
`have-reason-91`, ...): ARG1 is the node the relation would start from, ARG2 the node it would point to.

**Coordination and discourse concepts** (children `:op1`, `:op2`, ...): `and`, `or`, `multi-sentence`.

**Entity and quantity concepts**: `person`, `thing`, `name`, `date-entity`, `ordinal-entity`, `rate-entity`,
`percentage-entity`, `url-entity`, `temporal-quantity`, `monetary-quantity`, `distance-quantity`,
`area-quantity`, `volume-quantity`, `mass-quantity`, `speed-quantity`, `temperature-quantity`,
`seismic-quantity`.

**Named-entity types** (the concept of a node that has `:name`):

- `person`, `individual-person`, `animal`, `plant`, `language`, `nationality`
- social group: `family`, `ethnic-group`, `regional-group`, `religious-group`, `clan`, `organization`,
  `international-organization`, `business`, `company`, `government-organization`, `political-organization`,
  `political-party`, `criminal-organization`, `armed-organization`, `military`, `academic-organization`,
  `school`, `university`, `research-institute`, `association`, `sports-organization`, `team`, `league`,
  `religious-organization`
- geographic entity: `ocean`, `sea`, `lake`, `river`, `gulf`, `bay`, `strait`, `peninsula`, `mountain`,
  `volcano`, `valley`, `canyon`, `island`, `desert`, `forest`, `location`
- celestial body: `moon`, `planet`, `star`, `constellation`
- region: `local-region`, `country-region`, `world-region`, `continent`
- geo-political entity: `city`, `city-district`, `county`, `state`, `province`, `territory`, `country`,
  `human-settlement`, `country-partition`
- facility: `airport`, `station`, `port`, `tunnel`, `bridge`, `road`, `railway-line`, `canal`, `building`,
  `theater`, `museum`, `palace`, `hotel`, `worship-place`, `market`, `sports-facility`, `park`, `zoo`,
  `amusement-park`
- vehicle and product: `vehicle`, `ship`, `aircraft`, `aircraft-type`, `spaceship`, `car-make`, `product`
- cultural artifact: `work-of-art`, `picture`, `music`, `literature`, `dance`, `show`, `broadcast-program`,
  `publication`, `book`, `newspaper`, `magazine`, `journal`, `cultural-activity`
- event: `event`, `incident`, `natural-disaster`, `earthquake`, `war`, `conference`, `game`, `festival`,
  `ceremony`
- other: `law`, `court-decision`, `treaty`, `award`, `food-dish`, `writing-script`, `music-key`,
  `musical-note`, `variable`, `computer-program`, `disease`, `medical-condition`, `gene`, `protein`,
  `cell`, `species`, `taxon`

A named entity is `(x / <type> :name (n / name :op1 "word" :op2 "word" ...))`, one `:opN` per word of the name.

**Special values**: `umr-unknown` (a questioned element), `-` (negative polarity), `+`.

## 3. Relations

**Participant roles**: `:ARG0`, `:ARG1`, `:ARG2`, `:ARG3`, `:ARG4`, `:ARG5`, as numbered in the PropBank
roleset of the predicate (or in the table of section 2).
For a predicate that has no roleset, the general roles: `:actor`, `:undergoer`, `:theme`, `:recipient`,
`:experiencer`, `:stimulus`, `:causer`, `:force`, `:affectee`.

**Non-participant relations**:

- modification: `:mod`, `:possessor`, `:part-of` (the part is the parent), `:part` (the whole is the parent),
  `:topic`, `:medium`, `:group`, `:material`, `:age`, `:example`
- time and place: `:temporal`, `:place`, `:direction`, `:path`, `:start`, `:goal`, `:source`, `:duration`,
  `:frequency`
- circumstance: `:manner`, `:instrument`, `:companion`, `:beneficiary`, `:cause`, `:reason`, `:purpose`,
  `:condition`, `:concession`, `:concessive-condition`, `:apprehensive`, `:pure-addition`, `:substitute`,
  `:subtraction`, `:extent`
- quantity: `:quant`, `:unit`, `:ord`, `:range`, `:scale`, `:value`
- names and lists: `:name`, `:opN` (`:op1`, `:op2`, ...), `:li`
- inside `date-entity`: `:calendar`, `:century`, `:day`, `:dayperiod`, `:decade`, `:era`, `:month`,
  `:quarter`, `:season`, `:time`, `:timezone`, `:weekday`, `:year`, `:year2`
- other: `:quote`, `:vocative`, `:polite`, `:other-role`

Not used: `:location`, `:poss`, `:time` outside `date-entity`, `:modpred`, `:wiki`, `:domain`.

## 4. Attributes and their values

| attribute | on | values |
|---|---|---|
| `:aspect` | every event | `state`, `habitual`, `activity`, `endeavor`, `performance`, `process`; finer: `reversible-state`, `irreversible-state`, `inherent-state`, `point-state`, `undirected-activity`, `directed-activity`, `semelfactive`, `undirected-endeavor`, `directed-endeavor`, `incremental-accomplishment`, `nonincremental-accomplishment`, `directed-achievement`, `reversible-directed-achievement`, `irreversible-directed-achievement` |
| `:modal-strength` | event | `full-affirmative`, `partial-affirmative`, `neutral-affirmative`, `neutral-negative`, `partial-negative`, `full-negative`, `unspecified` |
| `:polarity` | any concept | `-`, `umr-unknown` |
| `:mode` | event | `imperative`, `interrogative`, `expressive` |
| `:refer-person` | `person`, `thing`, entity | `1st`, `2nd`, `3rd`, `4th`, `inclusive`, `exclusive`, `non-1st`, `non-3rd` |
| `:refer-number` | entity | `singular`, `non-singular`, `dual`, `paucal`, `plural`, `trial`, `greater-plural`, `non-dual-paucal`, `non-paucal` |
| `:degree` | property | `intensifier`, `downtoner`, `equal` |
| `:quant` | entity, quantity | a number written in digits, or a concept |

## 5. Document level

**Constants** (usable as an end of a triple): `root`, `author`, `document-creation-time`, `past-reference`,
`present-reference`, `future-reference`, `null-conceiver`, `purpose`, `have-condition`.

| group | relations | reading of `(A :relation B)` |
|---|---|---|
| `:temporal` | `:before`, `:after`, `:overlap`, `:contained`, `:depends-on` | A is the reference time, B the event or time placed against it. `:before`: B is before A. `:after`: B is after A. `:overlap`: B overlaps A. `:contained`: B lies inside A. `:depends-on`: the time B is fixed relative to A. `:contains` and `:includes` are not used. |
| `:modal` | `:modal` (only `(root :modal author)`), `:full-affirmative`, `:partial-affirmative`, `:neutral-affirmative`, `:neutral-negative`, `:partial-negative`, `:full-negative`, `:unspecified` | A is the conceiver (or the event that B is under), B the event or conceiver judged. |
| `:coref` | `:same-entity`, `:same-event`, `:subset-of` | `:same-entity`, `:same-event`: A is the earlier mention, B the later. `:subset-of`: A is a member or part of B. |

- Every event has `:aspect`, a temporal parent and a modal parent. Every time expression has a temporal parent.
- Coreference inside one sentence is a re-entrancy (one variable), not a `:coref` triple.
- Both ends of a `:coref` triple are entity or event nodes, never `name` nodes.
