// DOM Elements
const travelForm = document.getElementById('travel-form');
const resultsContainer = document.getElementById('results-container');

// Event Listener for form submission
travelForm.addEventListener('submit', function(e) {
    e.preventDefault();
    
    // Get form values
    const budget = parseInt(document.getElementById('budget').value);
    const days = parseInt(document.getElementById('days').value);
    const preferencesSelect = document.getElementById('preferences');
    const selectedPreferences = Array.from(preferencesSelect.selectedOptions).map(option => option.value);
    
    // Generate a unique ID for this analysis session
    const analysisId = 'analysis_' + Date.now();
    
    // Show loading spinner
    resultsContainer.innerHTML = '<div class="spinner"></div>';
    
    // Send request to backend with analysis enabled
    fetch('/api/optimize', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            budget: budget,
            days: days,
            preferences: selectedPreferences,
            include_analysis: true,
            analysis_id: analysisId
        })
    })
    .then(response => response.json())
    .then(data => {
        displayResults(data, analysisId);
    })
    .catch(error => {
        console.error('Error:', error);
        resultsContainer.innerHTML = '<p>Error fetching recommendations. Please try again.</p>';
    });
});

// Function to display results
function displayResults(data, analysisId) {
    // Check if we have suggestions (no packages found)
    if (data.packages && data.packages.length === 0 && data.suggestions) {
        displaySuggestionsWithAnalysis(data.suggestions, data.analysis, analysisId);
        return;
    }
    
    // Display packages and provide link to analysis
    if (data.packages && data.packages.length > 0) {
        displayPackagesWithAnalysisLink(data.packages, analysisId);
    } else if (data.length > 0) {
        // For backward compatibility with old API format
        displayPackages(data);
    } else {
        resultsContainer.innerHTML = '<p>No packages found matching your criteria. Try adjusting your preferences.</p>';
    }
}

// Function to display suggestions with analysis
function displaySuggestionsWithAnalysis(suggestions, analysis, analysisId) {
    let html = `
    <div class="no-packages-with-analysis">
        <div class="no-packages-message">
            <h3>No Packages Found</h3>
            <p>Based on your current preferences, we couldn't find any packages that match your criteria.</p>
            
            <div class="suggestions-section">
                <h4>Suggestions to Improve Your Search</h4>
                <ul class="suggestions-list">`;
    
    suggestions.forEach(suggestion => {
        html += `<li class="suggestion-item">${suggestion.message}</li>`;
    });
    
    html += `</ul>
            </div>
        </div>
        
        <div class="analysis-preview">
            <h4>How the Algorithm Worked</h4>
            <div class="algorithm-preview">`;
    
    // Show a preview of the algorithm steps
    analysis.steps.forEach(step => {
        html += `
        <div class="step-preview">
            <div class="step-header">
                <span class="step-number">Step ${step.step}</span>
                <h5>${step.title}</h5>
            </div>
            <p class="step-result">${step.result}</p>
        </div>`;
    });
    
    html += `
            </div>
            <a href="/analysis?id=${analysisId}" class="btn">View Full Algorithm Analysis</a>
        </div>
    </div>`;
    
    resultsContainer.innerHTML = html;
}

// Function to display packages with a link to analysis
function displayPackagesWithAnalysisLink(packages, analysisId) {
    let html = `
    <div class="results-with-analysis-link">
        <div class="packages-section">
            <h3>Recommended Packages</h3>`;
    
    packages.forEach(item => {
        // Handle both new and old API formats
        const pkg = item.destination || item;
        const total_cost = item.total_cost || (pkg.price_per_day * document.getElementById('days').value);
        const value_score = item.value_score;
        
        html += `
        <div class="package-card">
            <div class="package-header">
                <h3>${pkg.name}</h3>
                <p>${pkg.location}</p>
            </div>
            <div class="package-details">
                <div class="detail-item">
                    <span class="detail-label">Total Cost:</span>
                    <span class="detail-value">₹${total_cost}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Duration:</span>
                    <span class="detail-value">${document.getElementById('days').value} days</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Rating:</span>
                    <span class="detail-value">${pkg.rating}/5</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Activities:</span>
                    <span class="detail-value">${pkg.activities.join(', ')}</span>
                </div>`;
        
        if (value_score !== undefined) {
            html += `
                <div class="value-score">
                    Value Score: ${value_score.toFixed(2)}
                </div>`;
        }
        
        html += `
            </div>
        </div>`;
    });
    
    html += `
        </div>
        <div class="analysis-link-section">
            <a href="/analysis?id=${analysisId}" class="btn">View Detailed Algorithm Analysis</a>
            <p>Click the button above to see a detailed breakdown of how the SmartTrip Planner algorithm worked for your inputs.</p>
        </div>
    </div>`;
    
    resultsContainer.innerHTML = html;
}

// Function to display packages (original function)
function displayPackages(packages) {
    let html = '';
    packages.forEach(item => {
        // Handle both new and old API formats
        const pkg = item.destination || item;
        const total_cost = item.total_cost || (pkg.price_per_day * document.getElementById('days').value);
        const value_score = item.value_score;
        
        html += `
        <div class="package-card">
            <div class="package-header">
                <h3>${pkg.name}</h3>
                <p>${pkg.location}</p>
            </div>
            <div class="package-details">
                <div class="detail-item">
                    <span class="detail-label">Total Cost:</span>
                    <span class="detail-value">₹${total_cost}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Duration:</span>
                    <span class="detail-value">${document.getElementById('days').value} days</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Rating:</span>
                    <span class="detail-value">${pkg.rating}/5</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Activities:</span>
                    <span class="detail-value">${pkg.activities.join(', ')}</span>
                </div>`;
        
        if (value_score !== undefined) {
            html += `
                <div class="value-score">
                    Value Score: ${value_score.toFixed(2)}
                </div>`;
        }
        
        html += `
            </div>
        </div>`;
    });
    
    resultsContainer.innerHTML = html;
}

// Load destinations on page load
document.addEventListener('DOMContentLoaded', function() {
    // This could be used to preload destination data if needed
    console.log('SmartTrip Planner - Greedy-based Travel Optimizer loaded');
});