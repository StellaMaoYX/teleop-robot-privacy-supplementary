# Supplementary Materials: Revisiting Privacy Attitudes Toward Teleoperated Robots in the Era of In-Home Humanoids

This repository contains the supplementary materials for

> Evolone Layne*, Yaxuan Mao*, and Maya Cakmak. 2027. Revisiting Privacy Attitudes Toward Teleoperated Robots in the Era of In-Home Humanoids. In *Proceedings of the 2027 ACM/IEEE International Conference on Human-Robot Interaction (HRI '27)*. ACM. https://doi.org/10.1145/3833868.3874517


The paper reports (1) a review of privacy safeguards documented for commercially available robots and (2) two online surveys (N = 40 each, U.S. adults recruited through Prolific) on concerns about teleoperated humanoid robots in the home and on how far different safeguards address those concerns.

## Contents

```
.
├── README.md
├── LICENSE                      # MIT, for the code in analysis/
├── LICENSE-DATA                 # CC BY 4.0, for data and documents
├── CITATION.cff
├── safeguard-review/
│   ├── safeguards.csv           # 90 documented safeguards, one per row
│   └── robots_searched.csv      # all 21 robots searched; 18 had documented safeguards
├── survey1/
│   ├── questionnaire.pdf        # full instrument, incl. consent page and skip logic
│   └── summary.csv              # item-level summary statistics
├── survey2/
│   ├── questionnaire.pdf        # incl. safeguard illustrations and redaction images
│   └── summary.csv
└── analysis/
    ├── README.md                # how to run the scripts
    ├── requirements.txt
    └── descriptives.py          # means, SDs, proportions, Wilson 95% CIs
```
## Safeguard review

`safeguards.csv` lists all 90 safeguards coded in Section 4, documented for 18 of the 21 robots we searched. The submitted version of the paper reported 99 safeguards. That count came from our coding sheet, which had 99 rows, 9 of them empty placeholders; the camera-ready version reports the 90 actual safeguards. Columns:

| Column | Description |
|---|---|
| `id` | Safeguard number |
| `robot` | Manufacturer / product |
| `robot_category` | Home humanoid, home multi-purpose, social companion, cleaning, delivery, retail, security, healthcare, hospitality |
| `teleoperated` | Yes / Partial / No |
| `safeguard` | Short description of the safeguard |
| `category` | One of the categories in Table 1 |
| `physical_digital` | Physical or digital |
| `enforcement` | User-enacted or platform-enforced |
| `documentation` | Verified (stated in a source) or speculative (inferred from product descriptions) |
| `source_basis` | Manufacturer source or third-party source (news, reviews) |
| `independently_verified` | Whether the safeguard was tested by a party other than the manufacturer |
| `quote` | Text from the source supporting the entry |
| `source` | Source URL |

Sources are mostly manufacturers' own statements and were not independently verified. `robots_searched.csv` lists all 21 robots searched. For three of them (Tesla Optimus, Samsung Ballie, Apptronik Apollo) we found no public safeguard information.

## Surveys

Both surveys were reviewed by the University of Washington Human Subjects Division and determined to be exempt (STUDY00025539). Participants gave consent on the first page of each survey.

As stated in the consent information, individual responses are not shared. Each `summary.csv` gives, for every closed-ended item, the number of respondents, the mean or proportion, and the 95% confidence interval reported in the paper.

The questionnaires show participants publicly available product images of commercial humanoid robots. These images remain the property of their respective owners and are not covered by this repository's licenses.

## Analysis

The script needs only the Python standard library. It cannot be run on this repository alone because the raw responses are not released.

```
cd analysis
python descriptives.py RAW_RESPONSES.csv summary.csv
```

## Citation

If you use these materials, please cite the paper:

```bibtex
@inproceedings{layne2027revisiting,
  author    = {Layne, Evolone and Mao, Yaxuan and Cakmak, Maya},
  title     = {Revisiting Privacy Attitudes Toward Teleoperated Robots in the Era of In-Home Humanoids},
  booktitle = {Proceedings of the 2027 ACM/IEEE International Conference on Human-Robot Interaction},
  series    = {HRI '27},
  year      = {2027},
  publisher = {ACM},
  doi       = {10.1145/3833868.3874517}
}
```

## License

Data and documents are released under CC BY 4.0 (`LICENSE-DATA`). Code in `analysis/` is released under the MIT License (`LICENSE`). Third-party product images in the questionnaires are excluded.

## Contact

Evolone Layne (evolone@cs.washington.edu) and Yaxuan (Stella) Mao (stellayx@uw.edu), University of Washington.
