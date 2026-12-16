# W6 · 换自己的数据（示例数据演示）

个人 iMaPP 事件表暂无本地文件，这里用内置面板数据 `mpdta` 演示 `load_data` → `detect_design` → `from_stata` 的流程。


## ① load_data(mpdta)

```json
{
  "data_id": "d_27e7ece4",
  "data_uri": "statspai://data/d_27e7ece4",
  "n_rows": 2500,
  "n_cols": 5,
  "columns": [
    "countyreal",
    "year",
    "lemp",
    "first_treat",
    "treat"
  ],
  "dtypes": {
    "countyreal": "int64",
    "year": "int64",
    "lemp": "float64",
    "first_treat": "int64",
    "treat": "int64"
  },
  "missing": {},
  "head": [
    {
      "countyreal": 0,
      "year": 2003,
      "lemp": 8.162508833463924,
      "first_treat": 2004,
      "treat": 0
    },
    {
      "countyreal": 0,
      "year": 2004,
      "lemp": 8.27574365762768,
      "first_treat": 2004,
      "treat": 1
    },
    {
      "countyreal": 0,
      "year": 2005,
      "lemp": 8.30095273927446,
      "first_treat": 2004,
      "treat": 1
    },
    {
      "countyreal": 0,
      "year": 2006,
      "lemp": 8.079624746870858,
      "first_treat": 2004,
      "treat": 1
    },
    {
      "countyreal": 0,
      "year": 2007,
      "lemp": 8.141533201414179,
      "first_treat": 2004,
      "treat": 1
    }
  ],
  "numeric_summary": {
    "countyreal": {
      "mean": 249.5,
      "sd": 144.36615474083203,
      "min": 0.0,
      "max": 499.0,
      "n_unique": 500
    },
    "year": {
      "mean": 2005.0,
      "sd": 1.4144964899666774,
      "min": 2003.0,
      "max": 2007.0,
      "n_unique": 5
    },
    "lemp": {
      "mean": 8.197696280814936,
      "sd": 0.17186106893902672,
      "min": 7.688425594367222,
      "max": 8.774347881527198,
      "n_unique": 2500
    },
    "first_treat": {
      "mean": 1504.25,
      "sd": 868.6535621894621,
      "min": 0.0,
      "max": 2007.0,
      "n_unique": 4
    },
    "treat": {
      "mean": 0.35,
      "sd": 0.47706502325633326,
      "min": 0.0,
      "max": 1.0,
      "n_unique": 2
    }
  },
  "data_provenance": {
    "source": "sp.load_dataset('mpdta')",
    "source_type": "builtin_dataset",
    "statspai_version": "1.53.0",
    "simulated": true
  },
  "simulated": true,
  "warning": "mpdta is a SIMULATED replica, not the original data: estimates on it describe the simulation and must not be reported as findings about the real data.",
  "next_step": "Pass data_id to any estimator."
}
```


## ② detect_design(mpdta)

```json
{
  "design": "panel",
  "confidence": 1.0,
  "identified": {
    "unit": "countyreal",
    "time": "year"
  },
  "candidates": [
    {
      "design": "panel",
      "confidence": 1.0,
      "unit": "countyreal",
      "time": "year",
      "n_units": 500,
      "n_periods": 5,
      "n_obs": 2500,
      "fill_ratio": 1.0,
      "duplicate_pair_share": 0.0,
      "is_balanced": true,
      "score": 1.0
    },
    {
      "design": "panel",
      "confidence": 0.35,
      "unit": "countyreal",
      "time": "treat",
      "n_units": 500,
      "n_periods": 2,
      "n_obs": 2500,
      "fill_ratio": 1.0,
      "duplicate_pair_share": 0.65,
      "is_balanced": false,
      "score": 0.35
    },
    {
      "design": "rd",
      "confidence": 0.3,
      "running_var": "countyreal",
      "cutoff": 249.5,
      "left_share": 0.5,
      "right_share": 0.5,
      "n_unique": 500,
      "score": 0.5,
      "cutoff_inferred": true
    },
    {
      "design": "cross_section",
      "confidence": 0.0,
      "n_obs": 2500,
      "n_columns": 5
    }
  ],
  "n_obs": 2500,
  "columns": [
    "countyreal",
    "year",
    "lemp",
    "first_treat",
    "treat"
  ],
  "role_hints": [
    {
      "column": "year",
      "role": "time",
      "source": "name",
      "matched": "year"
    },
    {
      "column": "first_treat",
      "role": "treatment",
      "source": "name",
      "matched": "treat"
    },
    {
      "column": "treat",
      "role": "treatment",
      "source": "name",
      "matched": "treat"
    }
  ],
  "data_provenance": {
    "source": "handle:d_27e7ece4",
    "source_type": "handle",
    "data_id": "d_27e7ece4",
    "lineage": [
      {
        "data_id": "d_27e7ece4",
        "tool": "load_data",
        "n_rows": 2500,
        "n_cols": 5
      }
    ],
    "root": {
      "source": "sp.load_dataset('mpdta')",
      "source_type": "builtin_dataset",
      "statspai_version": "1.53.0",
      "simulated": true
    }
  }
}
```


## ③ from_stata("reghdfe ...")

```json
{
  "tool": "hdfe_ols",
  "arguments": {
    "formula": "lemp ~ first_treat | countyreal + year",
    "cluster": "countyreal"
  },
  "python_code": "sp.hdfe_ols('lemp ~ first_treat | countyreal + year', data=df, cluster='countyreal')",
  "notes": [],
  "ok": true,
  "semantics": [],
  "untranslated_options": [],
  "ignored_display_options": [],
  "unapplied_sample": null,
  "dropped": [],
  "complete": true,
  "source": "stata",
  "input": "reghdfe lemp first_treat, absorb(countyreal year) cluster(countyreal)"
}
```
