# -------------------------------
# Historical Strategy Engine: WW1 → WW2 (Python Prototype)
# -------------------------------

import matplotlib.pyplot as plt

# -------------------------------
# Step 0: Define Core Actors and State Vectors
# -------------------------------
core_actors = {
    "Germany": {
        "military_capacity": 85,
        "economic_stability": 15,
        "political_stability": 40,
        "public_radicalization": 15,
        "diplomatic_power": 30,
        "war_exhaustion": 70,
        "treaty_burden": 10,
        "territorial_ambition": 50,
    },
    "France": {
        "military_capacity": 80,
        "economic_stability": 60,
        "political_stability": 65,
        "public_radicalization": 10,
        "diplomatic_power": 80,
        "war_exhaustion": 40,
        "treaty_burden": 10,
        "territorial_ambition": 30,
    },
    "United Kingdom": {
        "military_capacity": 85,
        "economic_stability": 65,
        "political_stability": 70,
        "public_radicalization": 5,
        "diplomatic_power": 85,
        "war_exhaustion": 50,
        "treaty_burden": 10,
        "territorial_ambition": 20,
    },
    "Italy": {
        "military_capacity": 50,
        "economic_stability": 40,
        "political_stability": 35,
        "public_radicalization": 25,
        "diplomatic_power": 40,
        "war_exhaustion": 60,
        "treaty_burden": 20,
        "territorial_ambition": 50,
    },
    "United States": {
        "military_capacity": 70,
        "economic_stability": 80,
        "political_stability": 75,
        "public_radicalization": 5,
        "diplomatic_power": 80,
        "war_exhaustion": 20,
        "treaty_burden": 5,
        "territorial_ambition": 10,
    },
    "USSR": {
        "military_capacity": 60,
        "economic_stability": 30,
        "political_stability": 30,
        "public_radicalization": 50,
        "diplomatic_power": 25,
        "war_exhaustion": 60,
        "treaty_burden": 20,
        "territorial_ambition": 50,
    }
}

# -------------------------------
# Step 0b: Define Secondary Actors (Lightweight)
# -------------------------------
secondary_actors = {
    "Spain": {"political_stability": 70, "public_radicalization": 10},
    "Poland": {"political_stability": 65, "public_radicalization": 5, "military_capacity": 30},
    "Austria": {"political_stability": 60, "public_radicalization": 5, "military_capacity": 25}
}

# Add them to core_actors
core_actors.update(secondary_actors)
core_actor_names = list(core_actors.keys())

# -------------------------------
# Step 1: Define Relationships
# -------------------------------
relationships = {a: {b: {"diplomatic": 0, "military": 0, "economic": 0}
                     for b in core_actor_names if b != a}
                 for a in core_actor_names}

# Example initial hostility
relationships["Germany"]["France"]["diplomatic"] = -40
relationships["France"]["Germany"]["diplomatic"] = -40

relationships["Germany"]["United Kingdom"]["diplomatic"] = -30
relationships["United Kingdom"]["Germany"]["diplomatic"] = -30

relationships["Germany"]["USSR"]["diplomatic"] = -50
relationships["USSR"]["Germany"]["diplomatic"] = -50

# Initialize secondary actor relationships
for sa in secondary_actors:
    for a in core_actor_names:
        if a != sa:
            relationships[sa][a] = {"diplomatic": 0, "military": 0, "economic": 0}
            relationships[a][sa] = {"diplomatic": 0, "military": 0, "economic": 0}

# -------------------------------
# Step 2: Define Core Events (with conditions)
# -------------------------------
core_events = [
    {
        "name": "End WW1 - Armistice",
        "year": 1918,
        "effects": {
            
        },
        "relationship_modifiers": [
            
        ]
    },
    {
        "name": "Treaty of Versailles",
        "year": 1919,
        "effects": {
            "Germany": {
                "economic_stability": -35,
                "treaty_burden": +60,
                "public_radicalization": +25,
                "military_capacity": -60
            }
        },
        "relationship_modifiers": [
            ("Germany", "France", "diplomatic", -40),
            ("Germany", "United Kingdom", "diplomatic", -30),
            ("Germany", "United States", "diplomatic", -20)
        ]
    },
    {
        "name": "Weimar Republic Formation",
        "year": 1919,
        "effects": {
            "Germany": {"political_stability": +20, "public_radicalization": -5, "treaty_burden": -10},
            "France": {"military_capacity": -20},
            "United Kingdom": {"military_capacity": -20}
        },
        "relationship_modifiers": [
            ("Germany", "France", "diplomatic", +10),
            ("Germany", "United Kingdom", "diplomatic", +5)
        ]
    },
    {
        "name": "Beer Hall Putsch",
        "year": 1923,
        "effects": {
            "Germany": {"public_radicalization": +10, "political_stability": -5}
        },
        "relationship_modifiers": [
            ("Germany", "France", "diplomatic", -5),
            ("Germany", "Italy", "diplomatic", -5)
        ],
        "conditions": lambda actors, relationships: actors["Germany"]["political_stability"] < 50
    },
    {
        "name": "Dawes Plan",
        "year": 1924,
        "effects": {
            "Germany": {"economic_stability": +20, "treaty_burden": -10}
        },
        "relationship_modifiers": [
            ("Germany", "United States", "diplomatic", +15),
            ("Germany", "France", "diplomatic", +10)
        ]
    },
    {
        "name": "Great Depression",
        "year": 1929,
        "effects": {
            "Germany": {"economic_stability": -30, "public_radicalization": +20},
            "United States": {"economic_stability": -25},
            "France": {"economic_stability": -15},
            "United Kingdom": {"economic_stability": -15},
        },
        "relationship_modifiers": [
            ("Germany", "United States", "diplomatic", -10),
            ("Germany", "France", "diplomatic", -5),
            ("France", "United Kingdom", "diplomatic", -5)
        ]
    },
    {
        "name": "Rise of Hitler",
        "year": 1933,
        "effects": {
            "Germany": {"public_radicalization": +20, "political_stability": -10, "military_capacity": +10, "territorial_ambition": +10, "economic_stability": +15}
        },
        "relationship_modifiers": [
            ("Germany", "France", "diplomatic", -20),
            ("Germany", "United Kingdom", "diplomatic", -15),
            ("Germany", "Italy", "diplomatic", +10)
        ],
        "conditions": lambda actors, relationships: actors["Germany"]["public_radicalization"] >= 15
    },
    {
        "name": "Spanish Civil War",
        "year": 1936,
        "effects": {
            "Spain": {"political_stability": -50, "public_radicalization": +40},
            "Germany": {"public_radicalization": +5, "political_stability": +5, "military_capacity": +5, "territorial_ambition": +5},
            "Italy": {"public_radicalization": +5, "political_stability": +5, "military_capacity": +5},
            "USSR": {"public_radicalization": +5, "political_stability": -5, "military_capacity": +5}
        },
        "relationship_modifiers": [
            ("Germany", "Spain", "diplomatic", +10),
            ("Italy", "Spain", "diplomatic", +15),
            ("USSR", "Spain", "diplomatic", -20)
        ]
    },
    {
        "name": "Remilitarization of Rhineland",
        "year": 1936,
        "effects": {
            "Germany": {"territorial_ambition": +5, "military_capacity": +15, "treaty_burden": -10},
            "France": {"military_capacity": +5},
            "United Kingdom": {"diplomatic_power": -5}
        },
        "relationship_modifiers": [
            ("Germany", "France", "diplomatic", -25),
            ("Germany", "United Kingdom", "diplomatic", -15),
            ("Germany", "Italy", "diplomatic", +5)
        ],
        "conditions": lambda actors, relationships: actors["Germany"]["military_capacity"] > 40 and actors["Germany"]["treaty_burden"] < 70
    },
    {
        "name": "Anschluss (Austria)",
        "year": 1938,
        "effects": {
            "Germany": {"territorial_ambition": +5, "military_capacity": +5, "economic_stability": +15},
            "Italy": {"diplomatic_power": -5}
        },
        "relationship_modifiers": [
            ("Germany", "Italy", "diplomatic", +10),
            ("Germany", "Austria", "diplomatic", +30)
        ],
        "conditions": lambda actors, relationships: actors["Germany"]["territorial_ambition"] > 55
    },
    {
        "name": "Munich Agreement",
        "year": 1938,
        "effects": {
            "Germany": {"territorial_ambition": +5, "diplomatic_power": +10},
            "France": {"diplomatic_power": -10},
            "United Kingdom": {"diplomatic_power": -10}
        },
        "relationship_modifiers": [
            ("Germany", "France", "diplomatic", +10),
            ("Germany", "United Kingdom", "diplomatic", +10)
        ],
        "conditions": lambda actors, relationships: actors["Germany"]["territorial_ambition"] > 60
    },
    {
        "name": "Invasion of Poland",
        "year": 1939,
        "effects": {
            "Germany": {"military_capacity": -5, "territorial_ambition": +5, "diplomatic_power": -10, "public_radicalization": +10},
            "France": {"war_exhaustion": +10},
            "United Kingdom": {"war_exhaustion": +10}
        },
        "relationship_modifiers": [
            ("Germany", "Poland", "diplomatic", -100),
            ("Germany", "France", "diplomatic", -50),
            ("Germany", "United Kingdom", "diplomatic", -50)
        ],
        "conditions": lambda actors, relationships: actors["Germany"]["territorial_ambition"] > 65 and actors["Germany"]["military_capacity"] > 70
    }
]

# -------------------------------
# Step 3: Secondary Actor Modifiers
# -------------------------------
secondary_actor_modifiers = [
    {
        "name": "Poland Border Tensions",
        "triggered": False,  # <-- new flag
        "effects": lambda core_actors, relationships: (
            core_actors["Poland"].__setitem__("political_stability",
                core_actors["Poland"]["political_stability"] - 5),
            core_actors["Poland"].__setitem__("public_radicalization",
                core_actors["Poland"]["public_radicalization"] + 5),
            core_actors["Germany"].__setitem__("public_radicalization",
                core_actors["Germany"]["public_radicalization"] + 3 * abs(relationships["Poland"]["Germany"]["diplomatic"]/100)),
            core_actors["Germany"].__setitem__("military_capacity",
                core_actors["Germany"]["military_capacity"] + 2 * max(0, -relationships["Poland"]["Germany"]["diplomatic"]/100))
        ),
        "conditions": lambda actors, relationships: (
            actors["Germany"]["territorial_ambition"] > 50 and 
            actors["Poland"]["political_stability"] < 70
        )
    }
]




# -------------------------------
# Step 4: Event Application Function
# -------------------------------
def apply_event(event, core_actors, relationships):
    # Direct effects
    for actor, changes in event["effects"].items():
        for attr, delta in changes.items():
            core_actors[actor][attr] += delta

    # Propagation via relationships
    for actor in core_actors:
        for other_actor in core_actors:
            if actor != other_actor:
                other_props = core_actors[other_actor]
                core_actors[actor]["public_radicalization"] += other_props.get("public_radicalization",0) * (-relationships[other_actor][actor]["diplomatic"]/100) * 0.05
                core_actors[actor]["military_capacity"] += other_props.get("military_capacity",0) * (-relationships[other_actor][actor]["diplomatic"]/100) * 0.05
                core_actors[actor]["political_stability"] += other_props.get("political_stability",0) * (relationships[other_actor][actor]["diplomatic"]/100) * 0.05
                core_actors[actor]["economic_stability"] += other_props.get("economic_stability",0) * (relationships[other_actor][actor]["diplomatic"]/100) * 0.05


    # Apply relationship modifiers
    if "relationship_modifiers" in event:
        for source, target, rel_type, delta in event["relationship_modifiers"]:
            relationships[source][target][rel_type] += delta

# -------------------------------
# Step 5: War Probability Function
# -------------------------------
def compute_war_probability(core_actors):
    germany = core_actors["Germany"]
    france = core_actors["France"]
    uk = core_actors["United Kingdom"]

    # Relative military vs main rivals
    rivals_military = france["military_capacity"] + uk["military_capacity"]
    military_factor = germany["military_capacity"] / (max(1, rivals_military) * 0.9)  # slightly smaller weight
    # print("<<<")
    # print(germany["military_capacity"], rivals_military, military_factor)
    # print(">>>")

    # Hitler’s internal motivation
    radicalization_factor = 0.3 * germany["public_radicalization"] / 100  # smaller weight early

    # Territorial ambition and diplomacy
    ambition_factor = 0.15 * germany["territorial_ambition"] / 100
    diplomacy_factor = 0.2 * germany["diplomatic_power"] / 100

    # War exhaustion reduces probability
    exhaustion_factor = 0.13 * germany["war_exhaustion"] / 100

    # Combine factors
    war_score = military_factor + radicalization_factor + ambition_factor - diplomacy_factor - exhaustion_factor

    # Clamp to [0,1]
    war_prob = max(0, min(1, war_score))
    # print(f"Computed war probability: {war_prob:.2f} (military_factor={military_factor:.2f}, radicalization_factor={radicalization_factor:.2f}, ambition_factor={ambition_factor:.2f}, diplomacy_factor={diplomacy_factor:.2f}, exhaustion_factor={exhaustion_factor:.2f})")
    return war_prob





# -------------------------------
# Step 6: Simulation Loop
# -------------------------------
war_threshold = 0.9
simulation_history = []

default_attrs = {
    "military_capacity": 10,
    "economic_stability": 10,
    "political_stability": 50,
    "public_radicalization": 0,
    "diplomatic_power": 10,
    "war_exhaustion": 0,
    "treaty_burden": 0,
    "territorial_ambition": 0
}


# print(core_actors["Germany"]["economic_stability"])
# Fill missing keys for all actors
for actor, props in core_actors.items():
    for k, v in default_attrs.items():
        props.setdefault(k, v)

# print(core_actors["Germany"]["economic_stability"])
core_actors["Germany"]["public_radicalization"] = 10  # lower than 15
core_actors["Germany"]["territorial_ambition"] = 45   # lower than 50
core_actors["Germany"]["economic_stability"] = 15


for event in sorted(core_events, key=lambda e: e["year"]):
    # print(core_actors["Germany"]["economic_stability"])
    print(f"Applying event: {event['name']} (Year {event['year']})")
    # print(core_actors["Germany"]["military_capacity"], core_actors["Germany"]["public_radicalization"], core_actors["Germany"]["territorial_ambition"], core_actors["Germany"]["treaty_burden"])
    if "conditions" in event:
        if not event["conditions"](core_actors, relationships):
            continue

    apply_event(event, core_actors, relationships)

    # Apply secondary modifiers
    for modifier in secondary_actor_modifiers:
        if not modifier.get("triggered", False) and (
        "conditions" not in modifier or modifier["conditions"](core_actors, relationships)):
            modifier["effects"](core_actors, relationships)
            modifier["triggered"] = True  # <-- mark as triggered


    print(event["year"])
    war_prob = compute_war_probability(core_actors)

    import copy
    print(f"Snapshot for year {event['year']}: Austria economic stability = {core_actors['Austria']['economic_stability']}")
    snapshot = copy.deepcopy(core_actors)
    snapshot["war_probability"] = war_prob
    snapshot["year"] = event["year"]
    simulation_history.append(snapshot)



    if war_prob >= war_threshold:
        print(f"Simulation triggered war at year {event['year']}, war_probability={war_prob:.2f}")
        break

# -------------------------------
# Step 7: Visualization
# -------------------------------
years = [snap["year"] for snap in simulation_history]
attributes = ["military_capacity", "economic_stability", "political_stability", "public_radicalization"]

for attr in attributes:
    plt.figure(figsize=(10,6))
    for actor in core_actors:
        values = [snap[actor].get(attr,0) for snap in simulation_history]
        plt.plot(years, values, marker='o', label=actor)
    plt.title(f"{attr.replace('_',' ').title()} Over Time")
    plt.xlabel("Year")
    plt.ylabel(attr.replace('_',' ').title())
    plt.legend()
    plt.grid(True)
    plt.show()

war_probs = [snap["war_probability"] for snap in simulation_history]
plt.figure(figsize=(10,6))
plt.plot(years, war_probs, marker='o', color='red', label="War Probability")
plt.axhline(y=war_threshold, color='black', linestyle='--', label="Threshold")
plt.title("War Probability Over Time")
plt.xlabel("Year")
plt.ylabel("Probability")
plt.ylim(0,1)
plt.legend()
plt.grid(True)
plt.show()
