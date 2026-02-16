# Simulation Question

How did postwar economic instability, political radicalization, and diplomatic fragmentation alter the probability of a second large-scale European war between 1918 and 1939?


# Timeline Boundary

Start Condition:
End of WW1

End Condition:
Two major powers enter war



# Actors

## Tier 1 — Core Actors
Germany, France, United Kingdom, Italy, United States, Soviet Union

## Tier 2 — Secondary Actors
Spain, Belgium, Netherlands, Switzerland, Austria, Poland, Czechoslovakia, Yugoslavia, Norway, Sweden, Denmark


# Initial Vectors

## Core Actors

### Germany
military_capacity: 30         # restricted by Treaty of Versailles
economic_stability: 25        # postwar devastation, reparations
political_stability: 40       # fledgling Weimar Republic, fragile
public_radicalization: 20     # moderate unrest, radical parties emerging
diplomatic_power: 30          # isolated, limited influence
war_exhaustion: 70            # heavy from WW1 losses
treaty_burden: 80             # severe reparations & territorial losses
territorial_ambition: 60      # high desire to revise borders

### France
military_capacity: 70         # victorious, relatively strong
economic_stability: 60        # recovery underway, some war damage
political_stability: 65       # stable democratic institutions
public_radicalization: 10     # moderate, mostly stable
diplomatic_power: 80          # strong in European affairs
war_exhaustion: 40            # some fatigue, but victorious
treaty_burden: 10             # minimal internal restrictions
territorial_ambition: 30      # limited, mostly defensive


### UK
military_capacity: 75         # strong navy, global influence
economic_stability: 65        # war debt but strong empire
political_stability: 70       # relatively stable
public_radicalization: 5      # low
diplomatic_power: 85          # key player in European & global diplomacy
war_exhaustion: 50            # moderate
treaty_burden: 10             # minimal
territorial_ambition: 20      # limited, mostly colonial focus


### Italy
military_capacity: 50         # moderate, some gains
economic_stability: 40        # postwar struggles, inflation
political_stability: 35       # weak parliamentary government
public_radicalization: 25     # social unrest rising
diplomatic_power: 40          # limited influence in central Europe
war_exhaustion: 60            # high, due to front battles
treaty_burden: 20             # some postwar constraints
territorial_ambition: 50      # moderate expansionist desires


### URSS
military_capacity: 60         # large army, recovering from civil war
economic_stability: 30        # post-civil war devastation
political_stability: 30       # consolidating Bolshevik power
public_radicalization: 50     # revolutionary ideology spreading
diplomatic_power: 25          # limited, mostly isolated
war_exhaustion: 60            # civil war fatigue
treaty_burden: 20             # limited international obligations
territorial_ambition: 50      # regional expansion possible


### US
military_capacity: 70         # strong, deployed globally late in WW1
economic_stability: 80        # postwar boom, creditor nation
political_stability: 75       # stable democracy
public_radicalization: 5      # low domestic unrest
diplomatic_power: 80          # major international influence
war_exhaustion: 20            # minimal domestic fatigue
treaty_burden: 5              # very few constraints
territorial_ambition: 10      # limited, isolationist tendencies


# Core Events

| Event                                           | Year | Description                              | Primary Effects                                                                                                                                            |
| ----------------------------------------------- | ---- | ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Treaty of Versailles**                        | 1919 | Punitive peace treaty imposed on Germany | Germany: economic_stability -35, treaty_burden +40, public_radicalization +25, military_capacity -50                                                       |
| **Weimar Republic Formation**                   | 1919 | Germany’s fragile democratic government  | Germany: political_stability +20, public_radicalization -5                                                                                                 |
| **Beer Hall Putsch**                            | 1923 | Hitler’s failed coup attempt             | Germany: public_radicalization +10, political_stability -5                                                                                                 |
| **Dawes Plan**                                  | 1924 | US-backed economic relief for Germany    | Germany: economic_stability +20, treaty_burden -10                                                                                                         |
| **Great Depression**                            | 1929 | Global economic collapse                 | Germany: economic_stability -30, public_radicalization +20; US: economic_stability -25; France: economic_stability -15; UK: economic_stability -15         |
| **Rise of Hitler / Nazi Party**                 | 1933 | Nazi Party consolidates power            | Germany: public_radicalization +30, political_stability -10, military_capacity +10                                                                         |
| **Remilitarization of the Rhineland**           | 1936 | Germany violates Versailles restrictions | Germany: military_capacity +20, treaty_burden -15; France: military_capacity +5; UK: diplomatic_power -5                                                   |
| **Anschluss (Austria)**                         | 1938 | Germany annexes Austria                  | Germany: territorial_ambition +10, military_capacity +5; Austria: political_stability -50; Italy: diplomatic_power -5                                      |
| **Munich Agreement**                            | 1938 | Cession of Sudetenland to Germany        | Germany: territorial_ambition +5, diplomatic_power +10; Czechoslovakia: territorial_ambition -20, political_stability -20; France/UK: diplomatic_power -10 |
| **Invasion of Czechoslovakia**                  | 1939 | Full occupation                          | Germany: territorial_ambition +10, military_capacity +5; Czechoslovakia: political_stability -50                                                           |
| **Invasion of Poland**                          | 1939 | Trigger for WWII                         | Germany: military_capacity -5; Poland: political_stability -50; UK/France: war_probability +50                                                             |
| **Declaration of War (UK & France vs Germany)** | 1939 | Formal start of WWII                     | war_probability crosses threshold → simulation ends                                                                                                        |


