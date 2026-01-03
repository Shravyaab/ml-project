import re
from typing import List, Dict, Any

class DocumentParser:
    def __init__(self):
        self.patterns = {
            'policyNumberPattern': r'Policy\s*#?\s*:?\s*([A-Z0-9-]+)',
            'effectiveDate': r'Effective\s*Date\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            'expiryDate': r'Expir[yation]*\s*Date\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            'coverageTerms': r'Coverage\s*Terms?\s*:?\s*([^.]+)'
        }
    
    def parseText(self, document: str, pattern_name: str) -> str:
        """Parse text using specified pattern."""
        pattern = self.patterns.get(pattern_name, pattern_name)
        match = re.search(pattern, document, re.IGNORECASE)
        return match.group(1) if match else ""
    
    def extractData(self, document: str, fields: List[str]) -> Dict[str, str]:
        """Extract multiple data fields from document."""
        extracted = {}
        for field in fields:
            extracted[field] = self.parseText(document, field)
        return extracted
    
    def searchText(self, document: str, search_term: str) -> List[str]:
        """Search for specific terms in document."""
        pattern = rf'\b{re.escape(search_term)}\b.*?[.!?]'
        matches = re.findall(pattern, document, re.IGNORECASE)
        return matches
    
    def classifyText(self, text: str, categories: List[str]) -> Dict[str, bool]:
        """Classify text into categories."""
        classification = {}
        for category in categories:
            classification[category] = bool(re.search(rf'\b{category}\b', text, re.IGNORECASE))
        return classification
    
    def validateData(self, data: Dict[str, Any], required_fields: List[str]) -> Dict[str, bool]:
        """Validate extracted data against required fields."""
        validation = {}
        for field in required_fields:
            validation[field] = field in data and bool(data[field])
        return validation