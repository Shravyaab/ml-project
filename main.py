from src.model import MLModel
from src.document_parser import DocumentParser
from sklearn.datasets import make_classification
import numpy as np

def main():
    # ML Model Demo
    print("=== ML Model Demo ===")
    X, y = make_classification(n_samples=1000, n_features=20, n_classes=2, random_state=42)
    
    model = MLModel()
    accuracy = model.train(X, y)
    print(f"Model accuracy: {accuracy:.3f}")
    
    predictions = model.predict(X[:5])
    print(f"Sample predictions: {predictions}")
    
    model.save('models/trained_model.pkl')
    print("Model saved successfully")
    
    # Document Parser Demo
    print("\n=== Document Parser Demo ===")
    parser = DocumentParser()
    
    # Sample insurance document
    document = """Policy #: ABC-123-456
    Effective Date: 01/15/2024
    Expiry Date: 01/15/2025
    Coverage Terms: This policy provides liability, collision, and comprehensive coverage.
    """
    
    # 1. Parse policy number
    policy_num = parser.parseText(document, 'policyNumberPattern')
    print(f"1. Policy Number: {policy_num}")
    
    # 2. Extract dates
    dates = parser.extractData(document, ['effectiveDate', 'expiryDate'])
    print(f"2. Extracted Dates: {dates}")
    
    # 3. Search for coverage terms
    coverage = parser.searchText(document, 'coverageTerms')
    print(f"3. Coverage Terms: {coverage}")
    
    # 4. Classify coverage text
    coverage_text = "liability, collision, and comprehensive coverage"
    classification = parser.classifyText(coverage_text, ['liability', 'collision', 'comprehensive'])
    print(f"4. Coverage Classification: {classification}")
    
    # 5. Validate extracted data
    required_fields = ['effectiveDate', 'expiryDate']
    validation = parser.validateData(dates, required_fields)
    print(f"5. Data Validation: {validation}")

if __name__ == "__main__":
    main()