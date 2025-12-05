# SmartTrip Planner - Greedy-based Travel Optimizer

## Project Overview

SmartTrip Planner is an innovative travel package optimization system that demonstrates the practical application of Design and Analysis of Algorithms (DAA) concepts. The system implements four major algorithmic strategies to solve real-world travel planning problems:

1. **Greedy Method** - For cost-effective package selection
2. **Dynamic Programming** - For multi-constraint optimization
3. **Backtracking** - For itinerary generation
4. **Branch and Bound** - For multi-city tour optimization

The system helps travelers make intelligent decisions by filtering and prioritizing travel packages based on budget, duration, and activity preferences while maximizing value.

## Features

- **Multi-Algorithm Implementation**: Demonstrates four core DAA strategies
- **Budget Optimization**: Finds the best travel packages within user-defined budgets
- **Activity Matching**: Personalizes recommendations based on user preferences
- **Interactive Visualization**: Shows step-by-step how algorithms work
- **Responsive Design**: Works seamlessly across devices
- **Educational Value**: Detailed analysis of algorithm performance

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Algorithms**: Greedy, Dynamic Programming, Backtracking, Branch and Bound

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/smarttrip-planner.git
   cd smarttrip-planner
   ```

2. Create a virtual environment:
   ```bash
   python -m venv myenv
   ```

3. Activate the virtual environment:
   - Windows: `myenv\Scripts\Activate.ps1`
   - macOS/Linux: `source myenv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run the application:
   ```bash
   python app.py
   ```

6. Access the application at `http://127.0.0.1:5000`

## Usage

1. Visit the home page to learn about the project and its features
2. Navigate to the optimizer page to input your travel preferences:
   - Budget: Your total travel budget
   - Duration: Number of travel days
   - Activities: Preferred activities (optional)
3. View recommended packages optimized by the selected algorithm
4. Explore the algorithm analysis page to understand how the optimization works

## Algorithms Explained

### Greedy Method
The greedy algorithm selects travel packages with the highest value-to-cost ratio, making locally optimal choices at each step to find a globally optimal solution.

### Dynamic Programming
Uses memoization to solve complex multi-constraint optimization problems efficiently.

### Backtracking
Systematically explores all possible itinerary combinations to find valid solutions.

### Branch and Bound
Optimizes multi-city tours by pruning branches that cannot lead to better solutions.

## Project Structure

```
SmartTrip Planner/
├── myenv/               # Virtual environment
├── static/              # Static assets
│   ├── script.js        # Client-side JavaScript
│   └── style.css        # Stylesheet
├── templates/           # HTML templates
│   ├── home.html        # Home page
│   ├── index.html       # Optimizer page
│   └── analysis.html    # Algorithm analysis page
├── app.py               # Main Flask application
├── requirements.txt     # Python dependencies
└── test_algorithm.py    # Algorithm tests
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -am 'Add new feature'`
4. Push to the branch: `git push origin feature-name`
5. Create a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Developed as a Design and Analysis of Algorithms course project
- Inspired by real-world travel planning challenges
- Implements educational algorithms in practical scenarios