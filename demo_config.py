"""
Demo Configuration for Disaster Climate Risk Planner
Hackathon Presentation Scenarios
"""

# Sample community scenarios for demo
DEMO_SCENARIOS = {
    "rural_kaduna": {
        "name": "Rural Community - Kaduna",
        "description": "We are a rural community near Kaduna with about 15,000 people. We face seasonal flooding during the rainy season, and many houses are built from mud bricks. We don't have a local hospital, only a small clinic, and no early warning system. Can you analyze our climate and disaster risks and suggest adaptation measures?",
        "region": "North Central",
        "population": 15000,
        "main_risks": ["Seasonal flooding", "Mud brick housing", "Limited healthcare"],
        "climate_type": "Tropical Savannah"
    },
    
    "urban_lagos": {
        "name": "Urban Community - Lagos",
        "description": "We are a coastal community in Lagos with about 50,000 people. We experience frequent coastal flooding, especially during high tides and storms. Our buildings are concrete but many are old and vulnerable. We have good healthcare access but our drainage system is inadequate. Can you help us plan for climate adaptation?",
        "region": "South West",
        "population": 50000,
        "main_risks": ["Coastal flooding", "Aging infrastructure", "Poor drainage"],
        "climate_type": "Tropical Rainforest"
    },
    
    "agricultural_kano": {
        "name": "Agricultural Community - Kano",
        "description": "We are a farming community in Kano with about 25,000 people. We're experiencing changing rainfall patterns and longer dry seasons. Our crops are failing more frequently and we're running out of water. We need help adapting our farming practices and water management. Can you analyze our situation?",
        "region": "North West",
        "population": 25000,
        "main_risks": ["Drought", "Crop failure", "Water scarcity"],
        "climate_type": "Tropical Savannah"
    },
    
    "delta_community": {
        "name": "Delta Community - Niger Delta",
        "description": "We are a fishing community in the Niger Delta with about 20,000 people. We face coastal erosion, oil pollution, and seasonal flooding. Our traditional fishing grounds are being affected and we need help protecting our livelihoods and adapting to these changes. Can you provide a risk assessment?",
        "region": "South South",
        "population": 20000,
        "main_risks": ["Coastal erosion", "Oil pollution", "Seasonal flooding"],
        "climate_type": "Tropical Rainforest"
    }
}

# Sample risk data for visualization
RISK_DATA = {
    "flood_risk": {
        "North Central": 0.8,
        "North East": 0.6,
        "North West": 0.4,
        "South East": 0.9,
        "South South": 0.95,
        "South West": 0.85
    },
    "drought_risk": {
        "North Central": 0.5,
        "North East": 0.9,
        "North West": 0.95,
        "South East": 0.3,
        "South South": 0.2,
        "South West": 0.4
    },
    "temperature_rise": {
        "North Central": 2.1,
        "North East": 2.5,
        "North West": 2.8,
        "South East": 1.8,
        "South South": 1.6,
        "South West": 1.9
    }
}

# Implementation phases for timeline
IMPLEMENTATION_PHASES = [
    {
        "phase": "Phase 1: Assessment",
        "duration": 2,
        "activities": ["Community survey", "Risk mapping", "Vulnerability assessment"],
        "cost_estimate": "$5,000 - $10,000"
    },
    {
        "phase": "Phase 2: Planning",
        "duration": 3,
        "activities": ["Strategy development", "Stakeholder engagement", "Resource planning"],
        "cost_estimate": "$10,000 - $20,000"
    },
    {
        "phase": "Phase 3: Implementation",
        "duration": 12,
        "activities": ["Infrastructure upgrades", "Capacity building", "Early warning systems"],
        "cost_estimate": "$50,000 - $100,000"
    },
    {
        "phase": "Phase 4: Monitoring",
        "duration": 6,
        "activities": ["Performance tracking", "Impact assessment", "Strategy refinement"],
        "cost_estimate": "$15,000 - $25,000"
    }
]

# Adaptation strategies by risk type
ADAPTATION_STRATEGIES = {
    "flooding": [
        "Elevated housing platforms",
        "Improved drainage systems",
        "Early warning systems",
        "Flood-resistant crops",
        "Community evacuation plans"
    ],
    "drought": [
        "Water harvesting systems",
        "Drought-resistant crops",
        "Irrigation improvements",
        "Water storage facilities",
        "Community water management"
    ],
    "coastal_erosion": [
        "Mangrove restoration",
        "Seawall construction",
        "Beach nourishment",
        "Coastal vegetation",
        "Relocation planning"
    ],
    "heat_waves": [
        "Cooling centers",
        "Heat-resistant housing",
        "Community awareness",
        "Emergency response plans",
        "Urban greening"
    ]
}

# Success metrics for evaluation
SUCCESS_METRICS = {
    "reduction_in_losses": "Decrease in property and crop losses due to climate events",
    "community_awareness": "Percentage of community members trained in disaster response",
    "infrastructure_resilience": "Number of climate-resilient infrastructure projects completed",
    "early_warning_coverage": "Percentage of community covered by early warning systems",
    "adaptation_adoption": "Number of households implementing adaptation measures"
}

def get_scenario_by_name(name):
    """Get a specific scenario by name"""
    return DEMO_SCENARIOS.get(name)

def get_all_scenarios():
    """Get all available scenarios"""
    return list(DEMO_SCENARIOS.keys())

def get_risk_data_for_region(region):
    """Get risk data for a specific region"""
    return {
        "flood_risk": RISK_DATA["flood_risk"].get(region, 0),
        "drought_risk": RISK_DATA["drought_risk"].get(region, 0),
        "temperature_rise": RISK_DATA["temperature_rise"].get(region, 0)
    }

def get_adaptation_strategies(risk_types):
    """Get adaptation strategies for specific risk types"""
    strategies = {}
    for risk_type in risk_types:
        if risk_type in ADAPTATION_STRATEGIES:
            strategies[risk_type] = ADAPTATION_STRATEGIES[risk_type]
    return strategies
