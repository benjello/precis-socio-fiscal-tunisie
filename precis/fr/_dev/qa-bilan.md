# Bilan de la reconstruction QA (engendré par scripts/qa_tout.py)

Base 2015, 154 cellules complètes sur années définitives, 21 opérations reconstruites (années non définitives exclues du verdict).
- bouclée : exportations_biens 100 % ; importations_biens 98 % ; tva 100 %
- stable : autres_impots_produits 64 % ; cotisations_sociales 65 % ; exportations_services 99 % ; impots_importations 80 % ; impots_production_importations 27 % ; interets 24 % ; prestations_especes 79 % ; remuneration_salaries 42 %
- instable : fbcf 32 % ; importations_services 113 % ; impots_courants 101 % ; loyers 45 % ; subventions_produits 96 % ; transferts_courants_divers 56 % ; transferts_entre_administrations 16 %
- anomalie : autres_transferts_courants 4 % ; consommation_finale 1828 % ; consommation_intermediaire 2 %
- D.61 cotisations seules 83-87 % ; D.62 hors CNAM 86-92 % (2020-2023).
- Par secteur (26 groupes, années définitives) : proches de l'attendu du secteur : exportations_biens emp. rdm 100 % ; exportations_services emp. rdm 99 % ; importations_biens res. rdm 98 % ; interets emp. apu_centrale 101 % ; prestations_especes emp. apu_secu 95 % ; remuneration_salaries emp. apu_centrale 98 % ; remuneration_salaries emp. apu_locale 93 % ; transferts_entre_administrations res. apu_locale 96 % ; tva res. apu_centrale 100 %.
- D.62 à grain fin (CNSS par branche + CNRPS + CNAM, 2018-2020) : 97.3-97.6 % de la ligne « sécurité sociale » de l'INS.
- Lignes du registre : 31 chiffrées, 1 non résolues, 29 figées sur une année passée.
- Nomenclature : 43 couples (base, opération) aux libellés INS qui changent de sens ou de mots à examiner (`qa-nomenclatures.csv`) ; les codes SCN restent stables.
- Recoupement TVA avec `reconstruire_comptes` (S13) : écart maximal 0.00 MD sur 9 ans.
