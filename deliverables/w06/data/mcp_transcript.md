# W6 · MCP 对话记录（Card 1995 锚点验证 + 审计链）

客户端：项目内 stdio MCP 客户端（`scripts/mcp_client.py`）

服务器：statspai 1.53.0，45 个工具


## ① load_data(dataset="card_1995")

> 取 data_id 句柄；返回 shape / dtypes / missing / head

```json
{
  "data_id": "d_e25d4e2d",
  "data_uri": "statspai://data/d_e25d4e2d",
  "n_rows": 3010,
  "n_cols": 9,
  "columns": [
    "lwage",
    "educ",
    "exper",
    "expersq",
    "black",
    "south",
    "smsa",
    "nearc4",
    "nearc2"
  ],
  "dtypes": {
    "lwage": "float64",
    "educ": "int64",
    "exper": "int64",
    "expersq": "int64",
    "black": "int64",
    "south": "int64",
    "smsa": "int64",
    "nearc4": "int64",
    "nearc2": "int64"
  },
  "missing": {},
  "head": [
    {
      "lwage": 6.30627536773682,
      "educ": 7,
      "exper": 16,
      "expersq": 256,
      "black": 1,
      "south": 0,
      "smsa": 1,
      "nearc4": 0,
      "nearc2": 0
    },
    {
      "lwage": 6.17586708068848,
      "educ": 12,
      "exper": 9,
      "expersq": 81,
      "black": 0,
      "south": 0,
      "smsa": 1,
      "nearc4": 0,
      "nearc2": 0
    },
    {
      "lwage": 6.5806393623352,
      "educ": 12,
      "exper": 16,
      "expersq": 256,
      "black": 0,
      "south": 0,
      "smsa": 1,
      "nearc4": 0,
      "nearc2": 0
    },
    {
      "lwage": 5.52146100997925,
      "educ": 11,
      "exper": 10,
      "expersq": 100,
      "black": 0,
      "south": 0,
      "smsa": 1,
      "nearc4": 1,
      "nearc2": 1
    },
    {
      "lwage": 6.59167385101318,
      "educ": 12,
      "exper": 16,
      "expersq": 256,
      "black": 0,
      "south": 0,
      "smsa": 1,
      "nearc4": 1,
      "nearc2": 1
    }
  ],
  "numeric_summary": {
    "lwage": {
      "mean": 6.261831955260217,
      "sd": 0.44379764068492106,
      "min": 4.60517024993896,
      "max": 7.78488922119141,
      "n_unique": 755
    },
    "educ": {
      "mean": 13.263455149501661,
      "sd": 2.6769128552950434,
      "min": 1.0,
      "max": 18.0,
      "n_unique": 18
    },
    "exper": {
      "mean": 8.856146179401993,
      "sd": 4.141671574970938,
      "min": 0.0,
      "max": 23.0,
      "n_unique": 24
    },
    "expersq": {
      "mean": 95.57906976744187,
      "sd": 84.61831430871867,
      "min": 0.0,
      "max": 529.0,
      "n_unique": 24
    },
    "black": {
      "mean": 0.2335548172757475,
      "sd": 0.4231624453087617,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    },
    "south": {
      "mean": 0.40365448504983387,
      "sd": 0.4907112602458,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    },
    "smsa": {
      "mean": 0.7129568106312293,
      "sd": 0.4524570799911211,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    },
    "nearc4": {
      "mean": 0.6820598006644518,
      "sd": 0.4657534729010638,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    },
    "nearc2": {
      "mean": 0.44086378737541526,
      "sd": 0.4965730864907271,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    }
  },
  "data_provenance": {
    "source": "sp.load_dataset('card_1995')",
    "source_type": "builtin_dataset",
    "statspai_version": "1.53.0",
    "simulated": false
  },
  "simulated": false,
  "next_step": "Pass data_id to any estimator."
}
```


## ② describe_data(data_id)

> 先看数据再看模型：行列、类型、缺失、极值

```json
{
  "n_rows": 3010,
  "n_cols": 9,
  "columns": [
    "lwage",
    "educ",
    "exper",
    "expersq",
    "black",
    "south",
    "smsa",
    "nearc4",
    "nearc2"
  ],
  "dtypes": {
    "lwage": "float64",
    "educ": "int64",
    "exper": "int64",
    "expersq": "int64",
    "black": "int64",
    "south": "int64",
    "smsa": "int64",
    "nearc4": "int64",
    "nearc2": "int64"
  },
  "missing": {},
  "head": [
    {
      "lwage": 6.30627536773682,
      "educ": 7,
      "exper": 16,
      "expersq": 256,
      "black": 1,
      "south": 0,
      "smsa": 1,
      "nearc4": 0,
      "nearc2": 0
    },
    {
      "lwage": 6.17586708068848,
      "educ": 12,
      "exper": 9,
      "expersq": 81,
      "black": 0,
      "south": 0,
      "smsa": 1,
      "nearc4": 0,
      "nearc2": 0
    },
    {
      "lwage": 6.5806393623352,
      "educ": 12,
      "exper": 16,
      "expersq": 256,
      "black": 0,
      "south": 0,
      "smsa": 1,
      "nearc4": 0,
      "nearc2": 0
    },
    {
      "lwage": 5.52146100997925,
      "educ": 11,
      "exper": 10,
      "expersq": 100,
      "black": 0,
      "south": 0,
      "smsa": 1,
      "nearc4": 1,
      "nearc2": 1
    },
    {
      "lwage": 6.59167385101318,
      "educ": 12,
      "exper": 16,
      "expersq": 256,
      "black": 0,
      "south": 0,
      "smsa": 1,
      "nearc4": 1,
      "nearc2": 1
    }
  ],
  "numeric_summary": {
    "lwage": {
      "mean": 6.261831955260217,
      "sd": 0.44379764068492106,
      "min": 4.60517024993896,
      "max": 7.78488922119141,
      "n_unique": 755
    },
    "educ": {
      "mean": 13.263455149501661,
      "sd": 2.6769128552950434,
      "min": 1.0,
      "max": 18.0,
      "n_unique": 18
    },
    "exper": {
      "mean": 8.856146179401993,
      "sd": 4.141671574970938,
      "min": 0.0,
      "max": 23.0,
      "n_unique": 24
    },
    "expersq": {
      "mean": 95.57906976744187,
      "sd": 84.61831430871867,
      "min": 0.0,
      "max": 529.0,
      "n_unique": 24
    },
    "black": {
      "mean": 0.2335548172757475,
      "sd": 0.4231624453087617,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    },
    "south": {
      "mean": 0.40365448504983387,
      "sd": 0.4907112602458,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    },
    "smsa": {
      "mean": 0.7129568106312293,
      "sd": 0.4524570799911211,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    },
    "nearc4": {
      "mean": 0.6820598006644518,
      "sd": 0.4657534729010638,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    },
    "nearc2": {
      "mean": 0.44086378737541526,
      "sd": 0.4965730864907271,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    }
  },
  "data_id": "d_e25d4e2d",
  "lineage": [
    {
      "data_id": "d_e25d4e2d",
      "tool": "load_data",
      "n_rows": 3010,
      "n_cols": 9,
      "source_provenance": {
        "source": "sp.load_dataset('card_1995')",
        "source_type": "builtin_dataset",
        "statspai_version": "1.53.0",
        "simulated": false
      }
    }
  ],
  "data_provenance": {
    "source": "handle:d_e25d4e2d",
    "source_type": "handle",
    "data_id": "d_e25d4e2d",
    "lineage": [
      {
        "data_id": "d_e25d4e2d",
        "tool": "load_data",
        "n_rows": 3010,
        "n_cols": 9
      }
    ],
    "root": {
      "source": "sp.load_dataset('card_1995')",
      "source_type": "builtin_dataset",
      "statspai_version": "1.53.0",
      "simulated": false
    }
  }
}
```


## ③ describe_data(选定列 + 前 5 行)

> 只看与 IV 设计相关的列

```json
{
  "n_rows": 5,
  "n_cols": 4,
  "columns": [
    "educ",
    "lwage",
    "exper",
    "black"
  ],
  "dtypes": {
    "educ": "int64",
    "lwage": "float64",
    "exper": "int64",
    "black": "int64"
  },
  "missing": {},
  "head": [
    {
      "educ": 16,
      "lwage": 6.51174545288086,
      "exper": 6,
      "black": 0
    },
    {
      "educ": 10,
      "lwage": 6.39692974090576,
      "exper": 17,
      "black": 1
    },
    {
      "educ": 12,
      "lwage": 6.68461179733276,
      "exper": 6,
      "black": 0
    },
    {
      "educ": 12,
      "lwage": 6.07073783874512,
      "exper": 14,
      "black": 0
    },
    {
      "educ": 10,
      "lwage": 6.12468338012695,
      "exper": 16,
      "black": 0
    }
  ],
  "numeric_summary": {
    "educ": {
      "mean": 12.0,
      "sd": 2.449489742783178,
      "min": 10.0,
      "max": 16.0,
      "n_unique": 3
    },
    "lwage": {
      "mean": 6.35774164199829,
      "sd": 0.25922206494576777,
      "min": 6.07073783874512,
      "max": 6.68461179733276,
      "n_unique": 5
    },
    "exper": {
      "mean": 11.8,
      "sd": 5.403702434442518,
      "min": 6.0,
      "max": 17.0,
      "n_unique": 4
    },
    "black": {
      "mean": 0.2,
      "sd": 0.44721359549995804,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    }
  },
  "data_id": "d_e25d4e2d",
  "lineage": [
    {
      "data_id": "d_e25d4e2d",
      "tool": "load_data",
      "n_rows": 3010,
      "n_cols": 9,
      "source_provenance": {
        "source": "sp.load_dataset('card_1995')",
        "source_type": "builtin_dataset",
        "statspai_version": "1.53.0",
        "simulated": false
      }
    }
  ],
  "data_provenance": {
    "source": "handle:d_e25d4e2d",
    "source_type": "handle",
    "data_id": "d_e25d4e2d",
    "lineage": [
      {
        "data_id": "d_e25d4e2d",
        "tool": "load_data",
        "n_rows": 3010,
        "n_cols": 9
      }
    ],
    "root": {
      "source": "sp.load_dataset('card_1995')",
      "source_type": "builtin_dataset",
      "statspai_version": "1.53.0",
      "simulated": false
    },
    "columns_requested": [
      "educ",
      "lwage",
      "exper",
      "black"
    ],
    "sample_n": 5,
    "sample_seed": 0,
    "sample_method": "uniform_min_key_seed0"
  }
}
```


## ④ ivreg（2SLS，nearc4 作 educ 的工具）

> 关注 estimate / se / ci / first-stage F / 基准值 0.1323

```json
{
  "method": "Two-Stage Least Squares",
  "model_type": "IV-2SLS",
  "dependent_var": "lwage",
  "n_obs": 3010,
  "estimand": "coefficient on educ",
  "estimate": 0.13228884000029573,
  "se": 0.04923323612102929,
  "pvalue": 0.007249813062785071,
  "ci": [
    0.0357545623095884,
    0.22882311769100305
  ],
  "alpha": 0.05,
  "report": {
    "status": "adjusted",
    "estimate": 0.13228884000029573,
    "ci": [
      0.038398600766763734,
      0.2611836536338571
    ],
    "level": 0.95,
    "ci_method": "anderson_rubin",
    "basis": [
      "first-stage F = 16.7 is below 104.7: the Wald interval with the 1.96 critical value under-covers (Lee, McCrary, Moreira and Porter 2022)."
    ],
    "refuse": null,
    "conventional": {
      "estimate": 0.13228884000029573,
      "se": 0.04923323612102929,
      "ci": [
        0.0357545623095884,
        0.22882311769100305
      ],
      "ci_method": "wald",
      "estimator": "Two-Stage Least Squares"
    },
    "alternatives": {
      "tF": {
        "critical_value": 2.755642433645018,
        "ci": [
          -0.0033803546004772256,
          0.2679580346010687
        ]
      },
      "anderson_rubin": {
        "ci": [
          0.038398600766763734,
          0.2611836536338571
        ],
        "bounded": true,
        "disjoint": false,
        "vcov": "classic"
      }
    },
    "term": "educ",
    "first_stage_F": 16.717591436451457,
    "n_instruments": 1
  },
  "citation_key": null,
  "focal_term": "educ",
  "focal_term_rule": "endogenous regressor",
  "coefficients": {
    "Intercept": {
      "estimate": 3.7527813413767706,
      "std_error": 0.8293408779119965,
      "t_statistic": 4.525016722707581,
      "p_value": 6.2734978510372086e-06,
      "conf_low": 2.126647678096911,
      "conf_high": 5.37891500465663
    },
    "educ": {
      "estimate": 0.13228884000029573,
      "std_error": 0.04923323612102929,
      "t_statistic": 2.6869824212873628,
      "p_value": 0.007249813062785071,
      "conf_low": 0.0357545623095884,
      "conf_high": 0.22882311769100305
    },
    "exper": {
      "estimate": 0.10749798568053039,
      "std_error": 0.021300607950508883,
      "t_statistic": 5.046709743228817,
      "p_value": 4.762572657171926e-07,
      "conf_low": 0.06573272780025428,
      "conf_high": 0.1492632435608065
    },
    "expersq": {
      "estimate": -0.002284071967013675,
      "std_error": 0.0003341327804201978,
      "t_statistic": -6.835821268841919,
      "p_value": 9.835833617831268e-12,
      "conf_low": -0.0029392242412082633,
      "conf_high": -0.0016289196928190861
    },
    "black": {
      "estimate": -0.13080189415808977,
      "std_error": 0.052872305334119185,
      "t_statistic": -2.4739207668647203,
      "p_value": 0.013418828612745749,
      "conf_low": -0.23447149232800632,
      "conf_high": -0.02713229598817321
    },
    "south": {
      "estimate": -0.10490053361918669,
      "std_error": 0.023073103623333407,
      "t_statistic": -4.546442270258896,
      "p_value": 5.671755298177387e-06,
      "conf_low": -0.1501412199491668,
      "conf_high": -0.05965984728920659
    },
    "smsa": {
      "estimate": 0.13132366286891012,
      "std_error": 0.030129835131388963,
      "t_statistic": 4.3585921494837,
      "p_value": 1.3529547965289789e-05,
      "conf_low": 0.07224646013946412,
      "conf_high": 0.19040086559835612
    }
  },
  "diagnostics": {
    "R-squared": 0.225200412441535,
    "N instruments": 1,
    "N endogenous": 1,
    "First-stage F (educ)": 16.71759143645098,
    "First-stage F p-value (educ)": 4.4515079440871094e-05,
    "Partial R² (educ)": 0.005536144003618126,
    "Hausman F-stat": 1.5390377957947023,
    "Hausman p-value": 0.2148580294204037,
    "KP rk cov type": "nonrobust",
    "KP rk LM": 16.66379345089093,
    "KP rk LM p-value": 4.4624631056658296e-05,
    "KP rk Wald F": 16.71759143645145,
    "Olea-Pflueger effective F": 16.717591436451457
  },
  "glance": {
    "method": "Two-Stage Least Squares",
    "nobs": 3010,
    "r_squared": 0.225200412441535,
    "df_resid": 3003,
    "df_model": 6
  },
  "violations": [],
  "warnings": [],
  "next_steps": [
    {
      "action": "sp.estat(result, 'firststage')",
      "reason": "Check first-stage F-statistic (Stock-Yogo threshold: F > 10)",
      "priority": "essential",
      "category": "diagnostics",
      "executable": true
    },
    {
      "action": "sp.estat(result, 'endogenous')",
      "reason": "Durbin-Wu-Hausman test: is IV actually needed vs OLS?",
      "priority": "essential",
      "category": "diagnostics",
      "executable": true
    },
    {
      "action": "sp.iv('lwage ~ exper + expersq + black + south + smsa + (educ ~ nearc4)', data=df, robust='hc1')",
      "reason": "Re-estimate with heteroskedasticity-robust standard errors",
      "priority": "recommended",
      "category": "robustness",
      "executable": true
    },
    {
      "action": "sp.margins(result, data=df)",
      "reason": "Compute average marginal effects for substantive interpretation",
      "priority": "recommended",
      "category": "diagnostics",
      "executable": true
    },
    {
      "action": "sp.oster_delta(data=df, y='lwage', x_base=[...], x_controls=[...])",
      "reason": "Oster (2019) coefficient stability — assess sensitivity to unobservables",
      "priority": "recommended",
      "category": "sensitivity",
      "executable": false
    },
    {
      "action": "sp.stepwise(data=df, y='lwage', x=[...], criterion='bic')",
      "reason": "Variable selection: 7 regressors — check if BIC prefers a more parsimonious model",
      "priority": "optional",
      "category": "robustness",
      "executable": false
    },
    {
      "action": "sp.esttab(result)",
      "reason": "Create publication-quality comparison table (text/LaTeX/Word/Excel)",
      "priority": "recommended",
      "category": "export",
      "executable": true
    },
    {
      "action": "sp.outreg2(result, filename='table.xlsx')",
  
```


## ⑤ audit_result(result_id)

> 四态：passed / failed / missing / not_applicable；后者带 reason 且不进分母

```json
{
  "method": "IV-2SLS",
  "method_family": "iv",
  "verdict": {
    "action": "report_adjusted",
    "estimate": 0.13228884000029573,
    "ci": [
      0.038398600766763734,
      0.2611836536338571
    ],
    "ci_method": "anderson_rubin",
    "reason": "first-stage F = 16.7 is below 104.7: the Wald interval with the 1.96 critical value under-covers (Lee, McCrary, Moreira and Porter 2022)."
  },
  "checks": [
    {
      "name": "weak_instrument",
      "question": "Does the first-stage F clear the F > 10 rule-of-thumb screen for weak instruments?",
      "status": "passed",
      "severity": "info",
      "importance": "high",
      "value": 16.71759143645098,
      "threshold": 10.0,
      "suggest_function": null,
      "rationale": "Staiger-Stock (1997) / Stock-Yogo (2005): below F≈10 the 2SLS sampling distribution is far from normal. F > 10 is an empirical screen, not a test of instrument validity (exclusion cannot be tested in a just-identified model) and not a guarantee against weak-IV distortion; pair it with weak-IV-robust inference."
    },
    {
      "name": "overid_test",
      "question": "Is the over-identification (Hansen J / Sargan) test passed?",
      "status": "not_applicable",
      "severity": "info",
      "importance": "medium",
      "value": null,
      "threshold": 0.05,
      "suggest_function": null,
      "rationale": "With more excluded instruments than endogenous regressors, a J test rejection is evidence that at least one instrument is invalid. A just-identified model has no over-identifying restriction, so the test does not exist there.",
      "reason": "just-identified; no restriction to test"
    },
    {
      "name": "anderson_rubin_ci",
      "question": "Has weak-IV-robust inference been computed?",
      "status": "missing",
      "severity": "info",
      "importance": "medium",
      "value": null,
      "threshold": null,
      "suggest_function": "sp.anderson_rubin_ci",
      "rationale": "Anderson-Rubin CIs are valid even under weak instruments — the safe inference to pair with 2SLS."
    }
  ],
  "summary": {
    "passed": 1,
    "failed": 0,
    "missing": 1,
    "not_applicable": 1,
    "n_total": 2
  },
  "coverage": 0.5,
  "result_id": "r_f4f48596"
}
```


## ⑥ audit_result(补跑 Anderson-Rubin)

> 弱工具稳健推断

```json
{
  "error": "audit_result does not accept argument(s) ['run']; the call was not run.",
  "error_kind": "unknown_argument",
  "tool": "audit_result",
  "unknown_arguments": [
    "run"
  ],
  "did_you_mean": {},
  "accepted_parameters": [
    "result_id"
  ],
  "hint": "describe_function(name='audit_result') lists the accepted parameters; arguments are never dropped silently.",
  "arguments": {
    "run": [
      "anderson_rubin"
    ]
  }
}
```


## ⑦ ivreg（改用 nearc2 作工具，稳健性）

> 与基准值对照，检验工具选择敏感性

```json
{
  "method": "Two-Stage Least Squares",
  "model_type": "IV-2SLS",
  "dependent_var": "lwage",
  "n_obs": 3010,
  "estimand": "coefficient on educ",
  "estimate": 0.34976357793080076,
  "se": 0.2007586602831211,
  "pvalue": 0.08157422642602624,
  "ci": [
    -0.043874821400565756,
    0.7434019772621673
  ],
  "alpha": 0.05,
  "report": {
    "status": "refuse",
    "estimate": null,
    "ci": null,
    "level": 0.95,
    "ci_method": null,
    "basis": [
      "first-stage F = 2.8 is below 104.7: the Wald interval with the 1.96 critical value under-covers (Lee, McCrary, Moreira and Porter 2022)."
    ],
    "refuse": "the instrument is too weak (first-stage F = 2.8) to bound the effect: the 95% weak-instrument-robust set is unbounded.",
    "conventional": {
      "estimate": 0.34976357793080076,
      "se": 0.2007586602831211,
      "ci": [
        -0.043874821400565756,
        0.7434019772621673
      ],
      "ci_method": "wald",
      "estimator": "Two-Stage Least Squares"
    },
    "alternatives": {
      "tF": {
        "critical_value": null,
        "ci": [
          null,
          null
        ]
      },
      "anderson_rubin": {
        "ci": [
          null,
          null
        ],
        "bounded": false,
        "disjoint": true,
        "vcov": "classic"
      }
    },
    "term": "educ",
    "first_stage_F": 2.8048594630623755,
    "n_instruments": 1
  },
  "citation_key": null,
  "focal_term": "educ",
  "focal_term_rule": "endogenous regressor",
  "coefficients": {
    "Intercept": {
      "estimate": 0.09255766787337248,
      "std_error": 3.3793758837255674,
      "t_statistic": 0.027388982776113374,
      "p_value": 0.9781513053155568,
      "conf_low": -6.533568008263132,
      "conf_high": 6.718683344009878
    },
    "educ": {
      "estimate": 0.34976357793080076,
      "std_error": 0.2007586602831211,
      "t_statistic": 1.742209165161516,
      "p_value": 0.08157422642602624,
      "conf_low": -0.043874821400565756,
      "conf_high": 0.7434019772621673
    },
    "exper": {
      "estimate": 0.19669027800742758,
      "std_error": 0.08311585544606785,
      "t_statistic": 2.366459166567272,
      "p_value": 0.018022276511589694,
      "conf_low": 0.03372050997496903,
      "conf_high": 0.3596600460398861
    },
    "expersq": {
      "estimate": -0.0024452287975528842,
      "std_error": 0.0005755928782784663,
      "t_statistic": -4.248191542720766,
      "p_value": 2.2205394068599724e-05,
      "conf_low": -0.0035738249883849023,
      "conf_high": -0.0013166326067208663
    },
    "black": {
      "estimate": 0.08872444138189821,
      "std_error": 0.20489185826028608,
      "t_statistic": 0.43303058567210795,
      "p_value": 0.6650236486590796,
      "conf_low": -0.31301814351016294,
      "conf_high": 0.4904670262739594
    },
    "south": {
      "estimate": -0.03041493629653539,
      "std_error": 0.07364179503807851,
      "t_statistic": -0.4130118811037742,
      "p_value": 0.6796273956859775,
      "conf_low": -0.17480839997973072,
      "conf_high": 0.11397852738665995
    },
    "smsa": {
      "estimate": 0.019006344930865223,
      "std_error": 0.10715715493782131,
      "t_statistic": 0.1773688835047346,
      "p_value": 0.8592306091657829,
      "conf_low": -0.19110250360967082,
      "conf_high": 0.22911519347140127
    }
  },
  "diagnostics": {
    "R-squared": -1.1715215208766265,
    "N instruments": 1,
    "N endogenous": 1,
    "First-stage F (educ)": 2.8048594630618395,
    "First-stage F p-value (educ)": 0.09408320128106681,
    "Partial R² (educ)": 0.000933147557544034,
    "Hausman F-stat": 5.789078966338223,
    "Hausman p-value": 0.01618612300782634,
    "KP rk cov type": "nonrobust",
    "KP rk LM": 2.808774148207972,
    "KP rk LM p-value": 0.09374998867148082,
    "KP rk Wald F": 2.8048594630623738,
    "Olea-Pflueger effective F": 2.8048594630623755
  },
  "glance": {
    "method": "Two-Stage Least Squares",
    "nobs": 3010,
    "r_squared": -1.1715215208766265,
    "df_resid": 3003,
    "df_model": 6
  },
  "violations": [
    {
      "kind": "assumption",
      "severity": "warning",
      "test": "weak_instrument",
      "value": 2.8048594630618395,
      "threshold": 10.0,
      "message": "First-stage F = 2.80 < 10.0 — weak instrument bias likely.",
      "recovery_hint": "Use sp.anderson_rubin_ci or sp.iv(..., method='liml').",
      "alternatives": [
        "sp.anderson_rubin_ci",
        "sp.iv"
      ]
    }
  ],
  "warnings": [
    "First-stage F = 2.80 < 10.0 — weak instrument bias likely."
  ],
  "next_steps": [
    {
      "action": "sp.estat(result, 'firststage')",
      "reason": "Check first-stage F-statistic (Stock-Yogo threshold: F > 10)",
      "priority": "essential",
      "category": "diagnostics",
      "executable": true
    },
    {
      "action": "sp.estat(result, 'endogenous')",
      "reason": "Durbin-Wu-Hausman test: is IV actually needed vs OLS?",
      "priority": "essential",
      "category": "diagnostics",
      "executable": true
    },
    {
      "action": "sp.iv('lwage ~ exper + expersq + black + south + smsa + (educ ~ nearc2)', data=df, robust='hc1')",
      "reason": "Re-estimate with heteroskedasticity-robust standard errors",
      "priority": "recommended",
      "category": "robustness",
      "executable": true
    },
    {
      "action": "sp.margins(result, data=df)",
      "reason": "Compute average marginal effects for substantive interpretation",
      "priority": "recommended",
      "category": "diagnostics",
      "executable": true
    },
    {
      "action": "sp.oster_delta(data=df, y='lwage', x_base=[...], x_controls=[...])",
      "reason": "Oster (2019) coefficient stability — assess sensitivity to unobservables",
      "priority": "recommended",
      "category": "sensitivity",
      "executable": false
    },
    {
      "action": "sp.stepwise(data=df, y='lwage', x=[...], criterion='bic')",
      "reason": "Variable selection: 7 regressors — check if BIC pr
```
