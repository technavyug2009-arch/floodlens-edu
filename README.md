<div align="center">

# FloodLens

**Explore how pavement, rainfall and blocked drains influence runoff.**

`Educational model` · `Python 3.10+` · `Offline` · `No dependencies`

</div>

An original small software prototype inspired by the FLOOD-LENS school mathematics project. Compare hypothetical urban zones and see how different assumptions change the estimated peak runoff.

## Model

For rainfall intensity *I* in millimetres per hour and drainage area *A* in hectares:

```
Q = C × I × A / 360  (m³/s)
available drainage = nominal capacity × (1 − blockage fraction)
excess = max(0, Q − available drainage)
```

Here *C* is an assumed runoff coefficient between zero and one. This is a simplified Rational Method calculation using the stated units; the available drainage calculation is a separate educational assumption, not a hydraulics model.

## Quick start

```sh
python3 floodlens.py example.json
python3 -m unittest -v
```

The example uses two hypothetical neighborhoods with identical rainfall and drain capacity, varying surface runoff coefficient. Change the numbers and compare the machine-readable output.

## Important limitations

This is **not a real-world forecast, engineering design tool or emergency warning system.** It does not predict flood depth, timing, water routing, infiltration, drainage networks, or weather. Use it only for classroom comparisons and illustrative exercises. The examples are synthetic, not measurements of actual places.

## Roadmap

- Add a classroom CSV export and visual chart.
- Document assumptions and include additional example calculations.
- Compare outcomes against published educational examples.

## Release status

Public source release. No private school records, personal data, site data or third-party code are included. See [LICENSE](LICENSE) for the MIT license.
