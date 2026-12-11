from pathlib import Path


RECIPE = """Baccarat Rouge 540-inspired home spray
Buy from a perfumery supplier. Use Iso E Super-type amberwood and Virginia cedarwood oil. For each 10% stock, dissolve 0.50 g and top up to 5 mL with perfumer's alcohol. Use a 1 mL syringe marked to 0.01 mL and a glass bottle.
Measure in mL, adding in this order:
Base: 0.30 fir balsam absolute (10%), 0.10 cedarwood, 0.20 ethyl maltol (10%) for sugar cane, 0.05 Evernyl (10%) for oakmoss.
Heart: 1.25 amberwood, 1.30 ambroxan (10%) for ambergris.
Top: 1.70 Hedione for jasmine, 0.10 saffron absolute (10%).
Swirl the 5 mL blend. Add 20 mL perfumer's alcohol (about 25 mL, 20% blend by volume). Cap, shake once, rest 3 weeks and decant off any settled sediment. Store tightly closed in a cool, dark cupboard. Check supplier IFRA Cat. 4 limits by weight. Patch-test the diluted spray for 24 h, then try one wrist spray. On paper, look for saffron and airy jasmine giving way to salty woods and a dry fir-sugar trail."""


def main():
    output = Path("/output")
    if not output.is_dir():
        output = Path(".")
    (output / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
