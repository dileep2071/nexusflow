import json

CONFIG = json.loads(r'''{
  "index": 4,
  "slug": "supply_chain",
  "folder": "04_Supply_Chain_Disruptions",
  "short": "NexusFlow",
  "title": "AI-Based Prediction of Hidden Supply Chain Disruptions Using Multi-Source Logistics Data",
  "tagline": "Find the fracture before the flow stops.",
  "domain": "Logistics control tower",
  "layout": "routes",
  "icon": "network",
  "colors": {
    "bg": "#11161b",
    "surface": "#1d262d",
    "surface2": "#2a353d",
    "text": "#f2f5f4",
    "muted": "#9eafb5",
    "accent": "#ffb45e",
    "accent2": "#62d4cf",
    "warm": "#ff6b57"
  },
  "features": [
    {
      "name": "supplier_on_time_pct",
      "label": "Supplier on-time rate",
      "unit": "%",
      "range": [
        35,
        100
      ],
      "default": 61,
      "description": "Recent supplier delivery reliability.",
      "kind": "numeric"
    },
    {
      "name": "lead_time_days",
      "label": "Mean lead time",
      "unit": "days",
      "range": [
        1,
        90
      ],
      "default": 42,
      "description": "Average replenishment lead time.",
      "kind": "numeric"
    },
    {
      "name": "lead_time_std_days",
      "label": "Lead-time variability",
      "unit": "days",
      "range": [
        0,
        35
      ],
      "default": 18,
      "description": "Variation in supplier lead times.",
      "kind": "numeric"
    },
    {
      "name": "inventory_coverage_days",
      "label": "Inventory coverage",
      "unit": "days",
      "range": [
        0,
        120
      ],
      "default": 12,
      "description": "Days of demand covered by stock.",
      "kind": "numeric"
    },
    {
      "name": "transport_delay_hours",
      "label": "Transport delay",
      "unit": "hours",
      "range": [
        0,
        120
      ],
      "default": 66,
      "description": "Average delay across active lanes.",
      "kind": "numeric"
    },
    {
      "name": "fuel_cost_index",
      "label": "Fuel-cost index",
      "unit": "index",
      "range": [
        60,
        180
      ],
      "default": 142,
      "description": "Normalized fuel-price pressure.",
      "kind": "numeric"
    },
    {
      "name": "port_congestion_index",
      "label": "Port congestion",
      "unit": "index",
      "range": [
        0,
        100
      ],
      "default": 78,
      "description": "Synthetic congestion at origin or destination.",
      "kind": "numeric"
    },
    {
      "name": "order_volume_units",
      "label": "Order volume",
      "unit": "units",
      "range": [
        100,
        50000
      ],
      "default": 28000,
      "description": "Volume moving through the network.",
      "kind": "numeric"
    },
    {
      "name": "supplier_concentration_pct",
      "label": "Supplier concentration",
      "unit": "%",
      "range": [
        5,
        100
      ],
      "default": 82,
      "description": "Share dependent on the largest suppliers.",
      "kind": "numeric"
    },
    {
      "name": "weather_disruption_index",
      "label": "Weather disruption",
      "unit": "index",
      "range": [
        0,
        100
      ],
      "default": 71,
      "description": "Severity of weather along logistics lanes.",
      "kind": "numeric"
    }
  ],
  "target": {
    "name": "disruption_event",
    "label": "Hidden disruption",
    "kind": "binary",
    "classes": [
      "Flow stable",
      "Disruption likely"
    ],
    "unit": "risk class",
    "description": "Synthetic multi-source logistics disruption label."
  },
  "model": {
    "family": "hist_gradient_boosting",
    "label": "Histogram Gradient Boosting",
    "task": "classification",
    "deep": false
  },
  "stages": [
    "Logistics vault",
    "Multi-source schema scan",
    "Ten-lane mapping",
    "Data quality diagnostics",
    "Network feature fusion",
    "Lane holdout split",
    "Boosting training",
    "Disruption validation",
    "Model serialization",
    "SQLite result commit"
  ],
  "engineering": [
    {
      "name": "delay_concentration_index",
      "op": "multiply",
      "left": 4,
      "right": 8
    },
    {
      "name": "inventory_lead_ratio",
      "op": "ratio",
      "left": 3,
      "right": 1
    },
    {
      "name": "reliability_congestion_balance",
      "op": "subtract",
      "left": 0,
      "right": 6
    }
  ],
  "hero_prompt": "Cinematic isometric view of a global logistics control tower at dusk, glowing orange shipping routes across a dark digital map, containers and cargo aircraft in miniature, graphite and teal premium style, no text, no logos, wide hero composition",
  "prediction_noun": "supply-chain disruption risk",
  "disclaimer": "Synthetic logistics demonstration only. It does not connect to live carriers or predict real company operations; validate decisions with current operational data.",
  "port": 5004,
  "rows": 1200,
  "seed": 7688,
  "dataset_file": "supply_chain_synthetic.csv",
  "dataset_zip": "supply_chain_dataset.zip",
  "multimodal": false,
  "version": "1.0.0"
}''')
