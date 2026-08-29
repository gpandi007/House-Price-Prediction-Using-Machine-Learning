from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

def add_slide_with_title_and_text(prs, title_text, bullet_points):
    slide_layout = prs.slide_layouts[1] # 1 is Title and Content
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    body_shape = slide.placeholders[1]

    title.text = title_text
    tf = body_shape.text_frame
    tf.word_wrap = True

    for i, point in enumerate(bullet_points):
        p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
        p.text = point
        p.level = 0
        p.font.size = Pt(22)

    return slide

def create_presentation():
    prs = Presentation()

    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0] # 0 is Title Slide
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "House Price Prediction"
    subtitle.text = "Using Machine Learning\nProject Overview & Results"

    # Slide 2: Executive Summary
    add_slide_with_title_and_text(prs, "1. Executive Summary", [
        "A predictive analytics system for estimating house market values.",
        "Uses property characteristics (area, bedrooms, etc.) as inputs.",
        "Automates property valuation instantly and accurately.",
        "Aims to assist home buyers, sellers, and real estate agencies."
    ])

    # Slide 3: The Problem
    add_slide_with_title_and_text(prs, "2. The Problem", [
        "Manual house price estimation is time-consuming and subjective.",
        "Prices fluctuate based on complex combinations of factors.",
        "Buyers and sellers often lack data-driven insights.",
        "Need for a fast, reliable, and automated valuation tool."
    ])

    # Slide 4: The Solution
    add_slide_with_title_and_text(prs, "3. The Solution", [
        "A Machine Learning pipeline that predicts house prices.",
        "Learns patterns from historical property data.",
        "Provides objective, instant price estimates.",
        "Accessible locally or via Docker for easy deployment."
    ])

    # Slide 5: How it Works (Overview)
    add_slide_with_title_and_text(prs, "4. How it Works (Overview)", [
        "1. Data Generation: Creates a robust dataset of properties.",
        "2. Model Training: Trains multiple ML algorithms on the data.",
        "3. Evaluation: Selects the best performing model based on accuracy.",
        "4. Prediction: Uses the best model to estimate prices for new properties."
    ])

    # Slide 6: Data Generation
    add_slide_with_title_and_text(prs, "5. Data & Features", [
        "Dataset contains 1,000 synthetically generated property records.",
        "Key Features Used for Prediction:",
        " - Area (sq ft)",
        " - Number of Bedrooms and Bathrooms",
        " - Age of the Property (years)",
        " - Parking Availability",
        " - Nearby Facilities Count"
    ])

    # Slide 7: Model Selection
    add_slide_with_title_and_text(prs, "6. Machine Learning Models", [
        "We evaluated three distinct regression algorithms:",
        "1. Linear Regression: Excellent for capturing linear relationships.",
        "2. Decision Tree Regressor: Captures non-linear patterns through rules.",
        "3. Random Forest Regressor: An ensemble method for high accuracy.",
        "The goal is to find the model that minimizes prediction error."
    ])

    # Slide 8: Training Process
    add_slide_with_title_and_text(prs, "7. Model Training Process", [
        "Data Split: 80% for training the model, 20% for testing.",
        "The models learn the relationship between features and the final price.",
        "Scikit-learn library powers the core training algorithms.",
        "The best model is saved automatically as 'best_model.pkl'."
    ])

    # Slide 9: Evaluation Metrics
    add_slide_with_title_and_text(prs, "8. Evaluation Metrics Used", [
        "MAE (Mean Absolute Error): Average absolute difference between predicted and actual prices.",
        "MSE (Mean Squared Error): Penalizes larger errors more heavily.",
        "R2 Score: Explains the variance in the target variable (closer to 1.0 is better).",
        "These metrics ensure we deploy a highly reliable model."
    ])

    # Slide 10: Model Performance
    add_slide_with_title_and_text(prs, "9. Model Performance Results", [
        "Linear Regression achieved the highest accuracy.",
        " - Best R2 Score: ~0.9886 (Explains ~98.8% of variance)",
        " - Decision Tree R2: ~0.9585",
        " - Random Forest R2: ~0.9799",
        "Linear Regression was selected as the final production model."
    ])

    # Slide 11: Prediction Example
    add_slide_with_title_and_text(prs, "10. Prediction Example", [
        "Input Details: 2500 sq ft, 3 Beds, 2 Baths, 10 Years old, Parking, 3 Facilities.",
        "The system processes these features through the trained Linear Regression model.",
        "Output: Predicts an estimated value of ~$509,291.19.",
        "Results are delivered instantly to the user."
    ])

    # Slide 12: Technologies Used
    add_slide_with_title_and_text(prs, "11. Core Technologies", [
        "Python: The primary programming language.",
        "Pandas & NumPy: For robust data manipulation and numerical operations.",
        "Scikit-learn: The industry-standard machine learning library.",
        "Docker: For seamless, environment-agnostic deployment."
    ])

    # Slide 13: Deployment (Docker)
    add_slide_with_title_and_text(prs, "12. Docker Deployment", [
        "The entire pipeline is containerized using Docker.",
        "Benefits:",
        " - No complex local environment setup required.",
        " - Consistent execution across all platforms.",
        " - Run the full pipeline with a single command: 'docker run --rm house-price-prediction'"
    ])

    # Slide 14: Benefits to the Customer
    add_slide_with_title_and_text(prs, "13. Business Benefits", [
        "Efficiency: Replaces slow, manual valuation processes.",
        "Accuracy: Data-driven insights minimize human error.",
        "Scalability: Easily handles thousands of property valuations.",
        "Competitive Advantage: Offers clients instant, reliable market estimates."
    ])

    # Slide 15: Q&A / Conclusion
    add_slide_with_title_and_text(prs, "14. Conclusion & Questions", [
        "We have successfully built and evaluated a highly accurate House Price Predictor.",
        "The system is ready for immediate deployment and use.",
        "Next Steps: Potential integration with web or mobile frontends.",
        "",
        "Thank you. Any Questions?"
    ])

    prs.save('House_Price_Prediction_Presentation.pptx')
    print("Successfully created 'House_Price_Prediction_Presentation.pptx' with 15 slides.")

if __name__ == '__main__':
    create_presentation()
