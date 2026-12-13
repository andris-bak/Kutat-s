# AxiomAI v0.1

A zip kicsomagolasa utan a mappaszerkezetet NE bontsd szet (src/, tests/, fixtures/).
Terminal a kicsomagolt AxiomAI mappaban:

    py -m pip install pyyaml
    py tests/test_checker.py
    py src/checker.py fixtures/valid
    py src/checker.py fixtures/invalid_missing_target
    py src/checker.py "UTVONAL\modules\default"

Szokozos vagy ekezetes utvonalat mindig idezojelbe tegyel.
A sajat Axiom-modulodat csak olvassa, nem modositja.
Ez nem az Axiom hivatalos validatora.
