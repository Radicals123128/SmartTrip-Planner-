from flask import Flask, render_template, request, jsonify, redirect
import json
import os

app = Flask(__name__)

# Sample data for destinations and packages
destinations_data = [
    {
        "id": 1,
        "name": "Mountain View Resort",
        "location": "Himalayas",
        "price_per_day": 1500,
        "rating": 4.5,
        "activities": ["Hiking", "Sightseeing", "Camping"]
    },
    {
        "id": 2,
        "name": "Beach Paradise",
        "location": "Maldives",
        "price_per_day": 2000,
        "rating": 4.8,
        "activities": ["Swimming", "Snorkeling", "Water Sports"]
    },
    {
        "id": 3,
        "name": "City Explorer",
        "location": "Paris",
        "price_per_day": 1800,
        "rating": 4.6,
        "activities": ["Museum Tour", "Shopping", "Food Tour"]
    },
    {
        "id": 4,
        "name": "Desert Adventure",
        "location": "Sahara",
        "price_per_day": 1200,
        "rating": 4.3,
        "activities": ["Camel Ride", "Stargazing", "Desert Safari"]
    }
]

# Store analysis data in a global variable (in a real app, you'd use a database or session)
analysis_storage = {}

# Original algorithm implementation for finding optimal packages
def find_optimal_packages(budget, days, preferences):
    """
    Algorithm to find optimal travel packages based on budget and preferences
    Uses greedy approach to maximize value within constraints
    """
    # Filter destinations based on budget
    affordable_destinations = []
    for dest in destinations_data:
        total_cost = dest["price_per_day"] * days
        if total_cost <= budget:
            affordable_destinations.append({
                "destination": dest,
                "total_cost": total_cost,
                "value_score": dest["rating"] * 100 - (dest["price_per_day"] / 10)
            })
    
    # Sort by value score (greedy approach)
    affordable_destinations.sort(key=lambda x: x["value_score"], reverse=True)
    
    # Filter by preferences if any
    if preferences:
        filtered_destinations = []
        for item in affordable_destinations:
            dest_activities = set(item["destination"]["activities"])
            pref_activities = set(preferences)
            if dest_activities.intersection(pref_activities):
                filtered_destinations.append(item)
        return filtered_destinations
    
    return affordable_destinations

# Algorithm implementation for finding optimal packages with visualization data
def find_optimal_packages_with_analysis(budget, days, preferences):
    """
    Algorithm to find optimal travel packages based on budget and preferences
    Uses greedy approach to maximize value within constraints
    Returns both results and analysis data for visualization
    """
    analysis_data = {
        "algorithm": {
            "name": "Greedy Algorithm",
            "description": "A greedy algorithm makes the locally optimal choice at each stage with the hope of finding a global optimum. In this case, we prioritize packages with the highest value scores.",
            "complexity": {
                "time": "O(n log n)",
                "space": "O(n)"
            },
            "steps_explanation": [
                "Filter packages within budget constraints",
                "Calculate value scores for each package",
                "Sort packages by value score in descending order",
                "Apply preference filtering if specified",
                "Return top packages"
            ]
        },
        "steps": [],
        "filtered_packages": [],
        "sorted_packages": [],
        "final_packages": [],
        "input_params": {
            "budget": budget,
            "days": days,
            "preferences": preferences
        }
    }
    
    # Step 1: Filter destinations based on budget
    affordable_destinations = []
    analysis_data["steps"].append({
        "step": 1,
        "title": "Budget Filtering",
        "description": f"Filtering destinations that fit within the ₹{budget} budget for {days} days",
        "details": []
    })
    
    for dest in destinations_data:
        total_cost = dest["price_per_day"] * days
        within_budget = total_cost <= budget
        analysis_data["steps"][-1]["details"].append({
            "destination": dest["name"],
            "total_cost": total_cost,
            "within_budget": within_budget
        })
        
        if within_budget:
            value_score = dest["rating"] * 100 - (dest["price_per_day"] / 10)
            affordable_destinations.append({
                "destination": dest,
                "total_cost": total_cost,
                "value_score": value_score
            })
            analysis_data["filtered_packages"].append({
                "name": dest["name"],
                "total_cost": total_cost,
                "value_score": value_score
            })
    
    analysis_data["steps"][-1]["result"] = f"Found {len(affordable_destinations)} affordable packages"
    
    # Step 2: Sort by value score (greedy approach)
    analysis_data["steps"].append({
        "step": 2,
        "title": "Value Scoring & Sorting",
        "description": "Calculating value scores and sorting packages by value (higher is better)",
        "details": []
    })
    
    # Calculate value scores for analysis
    for item in affordable_destinations:
        dest = item["destination"]
        value_score = dest["rating"] * 100 - (dest["price_per_day"] / 10)
        analysis_data["steps"][-1]["details"].append({
            "destination": dest["name"],
            "rating": dest["rating"],
            "price_per_day": dest["price_per_day"],
            "value_score": round(value_score, 2),
            "formula": f"{dest['rating']} × 100 - {dest['price_per_day']} ÷ 10 = {round(value_score, 2)}"
        })
    
    # Sort by value score
    affordable_destinations.sort(key=lambda x: x["value_score"], reverse=True)
    
    for item in affordable_destinations:
        analysis_data["sorted_packages"].append({
            "name": item["destination"]["name"],
            "value_score": round(item["value_score"], 2),
            "total_cost": item["total_cost"]
        })
    
    analysis_data["steps"][-1]["result"] = f"Sorted {len(affordable_destinations)} packages by value score"
    
    # Step 3: Filter by preferences if any
    if preferences:
        analysis_data["steps"].append({
            "step": 3,
            "title": "Preference Matching",
            "description": f"Filtering packages that match selected activities: {', '.join(preferences)}",
            "details": []
        })
        
        filtered_destinations = []
        for item in affordable_destinations:
            dest_activities = set(item["destination"]["activities"])
            pref_activities = set(preferences)
            match = dest_activities.intersection(pref_activities)
            
            analysis_data["steps"][-1]["details"].append({
                "destination": item["destination"]["name"],
                "destination_activities": list(dest_activities),
                "selected_activities": list(pref_activities),
                "matching_activities": list(match),
                "match_found": len(match) > 0
            })
            
            if len(match) > 0:
                filtered_destinations.append(item)
        
        affordable_destinations = filtered_destinations
        analysis_data["steps"][-1]["result"] = f"Found {len(affordable_destinations)} packages matching preferences"
    else:
        # Add step for no preferences
        analysis_data["steps"].append({
            "step": 3,
            "title": "Preference Matching",
            "description": "No preferences selected. All affordable packages are considered.",
            "details": [],
            "result": "No preferences specified. All affordable packages are included."
        })
    
    # Prepare final packages for analysis
    for i, item in enumerate(affordable_destinations[:3]):
        analysis_data["final_packages"].append({
            "rank": i + 1,
            "name": item["destination"]["name"],
            "value_score": round(item["value_score"], 2),
            "total_cost": item["total_cost"]
        })
    
    # Add final selection step
    analysis_data["steps"].append({
        "step": 4,
        "title": "Final Selection",
        "description": "Selecting the top packages with the highest value scores",
        "details": [],
        "result": f"Selected {len(affordable_destinations[:3])} top packages"
    })
    
    return affordable_destinations, analysis_data

def get_suggestions(budget, days, preferences):
    """
    Provide suggestions when no packages are available
    """
    suggestions = []
    
    # Find the cheapest package
    min_cost = float('inf')
    cheapest_package = None
    for dest in destinations_data:
        total_cost = dest["price_per_day"] * days
        if total_cost < min_cost:
            min_cost = total_cost
            cheapest_package = dest
    
    # Suggest increasing budget if needed
    if min_cost > budget and cheapest_package is not None:
        suggestions.append({
            "type": "budget",
            "message": f"Increase your budget by at least ₹{int(min_cost - budget)} to afford the cheapest package ({cheapest_package['name']})",
            "amount": min_cost - budget
        })
    
    # Suggest increasing days if preferences are too restrictive
    if preferences and len(preferences) > 0:
        suggestions.append({
            "type": "preferences",
            "message": "Try reducing your activity preferences to get more options"
        })
    
    # Suggest increasing days
    suggestions.append({
        "type": "days",
        "message": "Consider increasing the number of travel days to access more packages"
    })
    
    return suggestions

@app.route('/')
def index():
    return render_template('home.html')

@app.route('/optimizer')
def optimizer():
    return render_template('index.html')

@app.route('/analysis')
def analysis():
    # Get analysis ID from query parameter if available
    analysis_id = request.args.get('id')
    if analysis_id:
        # If we have an ID, check if we have the data
        if analysis_id in analysis_storage:
            return render_template('analysis.html', analysis_id=analysis_id)
        else:
            # If no data found, redirect to optimizer
            return redirect('/optimizer')
    else:
        # No ID provided, redirect to optimizer
        return redirect('/optimizer')

@app.route('/api/destinations')
def get_destinations():
    return jsonify(destinations_data)

@app.route('/api/optimize', methods=['POST'])
def optimize_package():
    data = request.get_json()
    budget = data.get('budget', 1000)
    days = data.get('days', 5)
    preferences = data.get('preferences', [])
    include_analysis = data.get('include_analysis', False)
    analysis_id = data.get('analysis_id', None)
    
    if include_analysis:
        optimal_packages, analysis_data = find_optimal_packages_with_analysis(budget, days, preferences)
        
        # Store analysis data for later retrieval
        if analysis_id:
            analysis_storage[analysis_id] = analysis_data
        
        # If no packages found, provide suggestions and analysis
        if len(optimal_packages) == 0:
            suggestions = get_suggestions(budget, days, preferences)
            return jsonify({
                "packages": [],
                "suggestions": suggestions,
                "analysis": analysis_data,
                "analysis_id": analysis_id
            })
        
        return jsonify({
            "packages": optimal_packages[:3],  # Return top 3 packages
            "analysis": analysis_data,
            "analysis_id": analysis_id
        })
    else:
        optimal_packages = find_optimal_packages(budget, days, preferences)
        
        # If no packages found, provide suggestions
        if len(optimal_packages) == 0:
            suggestions = get_suggestions(budget, days, preferences)
            return jsonify({
                "packages": [],
                "suggestions": suggestions
            })
        
        return jsonify({
            "packages": optimal_packages[:3]  # Return top 3 packages
        })

@app.route('/api/analysis/<analysis_id>')
def get_analysis(analysis_id):
    # Remove any query parameters that might be attached to the analysis_id
    clean_analysis_id = analysis_id.split('?')[0] if analysis_id else analysis_id
    if clean_analysis_id in analysis_storage:
        return jsonify(analysis_storage[clean_analysis_id])
    else:
        return jsonify({"error": "Analysis not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)