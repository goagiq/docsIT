# ARMS-docsIT Integration Guide
## Advanced Requirement Management System Integration

**Version**: 1.0.0  
**Date**: December 2024  
**System**: docsIT ARMS Integration

---

## Overview

This guide covers the integration of the Advanced Requirement Management System (ARMS) with RMF Integration into the existing docsIT infrastructure. The integration provides seamless requirement management, security controls, and risk monitoring while maintaining docsIT's core functionality.

---

## Integration Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    docsIT Core System                       │
├─────────────────────────────────────────────────────────────┤
│  • Document Analysis Engine                                │
│  • Template System                                         │
│  • MCP Server Framework                                    │
│  • Intelligence System                                     │
│  • Git Integration                                         │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                    ARMS Integration Layer                   │
├─────────────────────────────────────────────────────────────┤
│  • Requirement Management                                  │
│  • RMF Security Engine                                     │
│  • Knowledge Graph Engine                                  │
│  • Risk Monitoring                                         │
│  • Authorization Boundaries                                │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                    Neo4j Knowledge Graph                    │
│                    (Requirement Database)                   │
└─────────────────────────────────────────────────────────────┘
```

---

## Core Integration Points

### 1. Document Analysis Integration

**Location**: `src/docsit/rmf/integration/document_analysis.py`

```python
from docsit.core.analysis import DocumentAnalyzer
from docsit.rmf.requirements import RequirementManager

class ARMSDocumentAnalyzer(DocumentAnalyzer):
    """Enhanced document analyzer with requirement extraction"""
    
    def __init__(self):
        super().__init__()
        self.requirement_manager = RequirementManager()
    
    def extract_requirements(self, document_path: str) -> List[Requirement]:
        """Extract requirements from documents with security classification"""
        # Use existing docsIT analysis
        analysis_result = self.analyze_document(document_path)
        
        # Extract requirements with ARMS enhancement
        requirements = []
        for section in analysis_result.sections:
            if self._contains_requirements(section):
                req = self._create_requirement_from_section(section)
                requirements.append(req)
        
        # Store in knowledge graph
        for req in requirements:
            self.requirement_manager.create_requirement(req)
        
        return requirements
    
    def _contains_requirements(self, section) -> bool:
        """Check if document section contains requirements"""
        requirement_keywords = [
            "shall", "must", "will", "should", "requirement",
            "specification", "constraint", "condition"
        ]
        
        text = section.content.lower()
        return any(keyword in text for keyword in requirement_keywords)
```

### 2. Template System Integration

**Location**: `src/docsit/rmf/integration/templates.py`

```python
from docsit.templates import TemplateManager
from docsit.rmf.requirements import RequirementTemplate

class ARMSTemplateManager(TemplateManager):
    """Enhanced template manager with RMF templates"""
    
    def __init__(self):
        super().__init__()
        self.rmf_templates = self._load_rmf_templates()
    
    def _load_rmf_templates(self) -> Dict[str, RequirementTemplate]:
        """Load RMF-specific requirement templates"""
        return {
            "security_requirement": RequirementTemplate(
                name="Security Requirement",
                fields=[
                    "id", "title", "description", "classification",
                    "security_controls", "risk_level", "stakeholders"
                ],
                validation_rules=self._get_security_validation_rules()
            ),
            "compliance_requirement": RequirementTemplate(
                name="Compliance Requirement",
                fields=[
                    "id", "title", "description", "standard",
                    "compliance_level", "evidence_required"
                ],
                validation_rules=self._get_compliance_validation_rules()
            )
        }
    
    def create_requirement_document(self, template_name: str, data: dict) -> str:
        """Create requirement document using RMF templates"""
        if template_name in self.rmf_templates:
            template = self.rmf_templates[template_name]
            return template.render(data)
        else:
            # Fall back to standard docsIT templates
            return super().create_document(template_name, data)
```

### 3. MCP Server Integration

**Location**: `src/docsit/rmf/integration/mcp_server.py`

```python
from docsit.mcp.server import MCPServer
from docsit.rmf.testing import RequirementValidator

class ARMSMCPServer(MCPServer):
    """Enhanced MCP server with requirement validation"""
    
    def __init__(self):
        super().__init__()
        self.requirement_validator = RequirementValidator()
        self._register_arms_commands()
    
    def _register_arms_commands(self):
        """Register ARMS-specific MCP commands"""
        self.register_command("validate_requirement", self._validate_requirement)
        self.register_command("test_security_controls", self._test_security_controls)
        self.register_command("assess_risk", self._assess_risk)
    
    def _validate_requirement(self, requirement_id: str) -> dict:
        """Validate requirement using Playwright MCP"""
        requirement = self.requirement_validator.get_requirement(requirement_id)
        
        # Run automated tests
        test_results = self.requirement_validator.run_validation_tests(requirement)
        
        # Update requirement status
        self.requirement_validator.update_requirement_status(
            requirement_id, test_results
        )
        
        return {
            "requirement_id": requirement_id,
            "validation_status": test_results.status,
            "test_results": test_results.details,
            "compliance_score": test_results.compliance_score
        }
    
    def _test_security_controls(self, requirement_id: str) -> dict:
        """Test security controls for a requirement"""
        return self.requirement_validator.test_security_controls(requirement_id)
    
    def _assess_risk(self, requirement_id: str) -> dict:
        """Assess risk for a requirement"""
        return self.requirement_validator.assess_risk(requirement_id)
```

---

## Configuration

### 1. Environment Variables

Add to your existing `.env` file:

```bash
# ARMS Integration Settings
ARMS_ENABLED=true
ARMS_NEO4J_URI=neo4j://localhost:7687
ARMS_NEO4J_USER=neo4j
ARMS_NEO4J_PASSWORD=your-password

# RMF Configuration
RMF_FRAMEWORK_VERSION=NIST_SP_800_53_R5
RMF_COMPLIANCE_LEVEL=HIGH
RMF_AUTO_VALIDATION=true

# Integration Settings
ARMS_AUTO_EXTRACT_REQUIREMENTS=true
ARMS_AUTO_CLASSIFY=true
ARMS_AUTO_VALIDATE=true
```

### 2. docsIT Configuration

Update `docsit.config.yaml`:

```yaml
# ARMS Integration Configuration
arms:
  enabled: true
  auto_extract: true
  auto_classify: true
  auto_validate: true
  
  # Knowledge Graph Settings
  knowledge_graph:
    database: neo4j
    uri: ${ARMS_NEO4J_URI}
    user: ${ARMS_NEO4J_USER}
    password: ${ARMS_NEO4J_PASSWORD}
  
  # RMF Settings
  rmf:
    framework: ${RMF_FRAMEWORK_VERSION}
    compliance_level: ${RMF_COMPLIANCE_LEVEL}
    auto_validation: ${RMF_AUTO_VALIDATION}
  
  # Integration Points
  integration:
    document_analysis: true
    templates: true
    mcp_server: true
    intelligence: true
    git: true
```

---

## Usage Examples

### 1. Extract Requirements from Documents

```python
from docsit.rmf.integration import ARMSDocumentAnalyzer

# Initialize analyzer
analyzer = ARMSDocumentAnalyzer()

# Extract requirements with security classification
requirements = analyzer.extract_requirements("requirements_doc.md")

for req in requirements:
    print(f"Requirement: {req.title}")
    print(f"Classification: {req.classification}")
    print(f"Security Controls: {req.security_controls}")
    print(f"Risk Level: {req.risk_level}")
```

### 2. Create RMF-Compliant Documents

```python
from docsit.rmf.integration import ARMSTemplateManager

# Initialize template manager
template_manager = ARMSTemplateManager()

# Create security requirement document
security_req_data = {
    "id": "SEC-001",
    "title": "User Authentication",
    "description": "Implement secure user authentication",
    "classification": "secret",
    "security_controls": ["AC-2", "AC-3"],
    "risk_level": "medium",
    "stakeholders": ["Security Team", "Development Team"]
}

document = template_manager.create_requirement_document(
    "security_requirement", security_req_data
)
```

### 3. Validate Requirements via MCP

```python
from docsit.rmf.integration import ARMSMCPServer

# Initialize MCP server
mcp_server = ARMSMCPServer()

# Validate requirement
validation_result = mcp_server.execute_command(
    "validate_requirement", {"requirement_id": "REQ-001"}
)

print(f"Validation Status: {validation_result['validation_status']}")
print(f"Compliance Score: {validation_result['compliance_score']}")
```

---

## Testing Integration

### 1. Run Integration Tests

```bash
# Test ARMS-docsIT integration
uv run pytest tests/integration/test_arms_docsit_integration.py -v

# Test specific integration points
uv run pytest tests/integration/test_document_analysis.py -v
uv run pytest tests/integration/test_template_integration.py -v
uv run pytest tests/integration/test_mcp_integration.py -v
```

### 2. Test End-to-End Workflow

```python
# test_end_to_end_workflow.py
def test_end_to_end_workflow():
    """Test complete ARMS-docsIT workflow"""
    
    # 1. Extract requirements from document
    analyzer = ARMSDocumentAnalyzer()
    requirements = analyzer.extract_requirements("test_requirements.md")
    
    # 2. Create RMF-compliant document
    template_manager = ARMSTemplateManager()
    document = template_manager.create_requirement_document(
        "security_requirement", requirements[0].dict()
    )
    
    # 3. Validate via MCP
    mcp_server = ARMSMCPServer()
    validation = mcp_server.execute_command(
        "validate_requirement", {"requirement_id": requirements[0].id}
    )
    
    # 4. Verify results
    assert validation["validation_status"] == "passed"
    assert validation["compliance_score"] >= 0.8
```

---

## Troubleshooting

### Common Integration Issues

#### 1. Neo4j Connection Failures

```bash
# Check Neo4j status
docker ps | grep neo4j

# Test connection
python -c "
from neo4j import GraphDatabase
driver = GraphDatabase.driver('neo4j://localhost:7687', auth=('neo4j', 'password'))
driver.verify_connectivity()
"
```

#### 2. Template Rendering Errors

```python
# Check template configuration
from docsit.rmf.integration import ARMSTemplateManager
template_manager = ARMSTemplateManager()
print(f"Available templates: {list(template_manager.rmf_templates.keys())}")

# Verify template fields
template = template_manager.rmf_templates["security_requirement"]
print(f"Required fields: {template.fields}")
```

#### 3. MCP Command Registration Issues

```python
# Check registered commands
from docsit.rmf.integration import ARMSMCPServer
mcp_server = ARMSMCPServer()
print(f"Registered commands: {mcp_server.get_registered_commands()}")

# Test command execution
try:
    result = mcp_server.execute_command("validate_requirement", {"requirement_id": "test"})
    print(f"Command result: {result}")
except Exception as e:
    print(f"Command error: {e}")
```

---

## Performance Considerations

### 1. Caching

```python
# Enable caching for frequently accessed data
from docsit.rmf.cache import RequirementCache

class CachedARMSDocumentAnalyzer(ARMSDocumentAnalyzer):
    def __init__(self):
        super().__init__()
        self.cache = RequirementCache()
    
    def extract_requirements(self, document_path: str) -> List[Requirement]:
        # Check cache first
        cache_key = f"requirements_{hash(document_path)}"
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        # Extract requirements
        requirements = super().extract_requirements(document_path)
        
        # Cache results
        self.cache[cache_key] = requirements
        return requirements
```

### 2. Batch Processing

```python
# Process multiple documents in batch
def process_documents_batch(document_paths: List[str]) -> List[List[Requirement]]:
    """Process multiple documents efficiently"""
    analyzer = ARMSDocumentAnalyzer()
    all_requirements = []
    
    # Process in batches of 10
    batch_size = 10
    for i in range(0, len(document_paths), batch_size):
        batch = document_paths[i:i + batch_size]
        
        # Process batch concurrently
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
            batch_results = list(executor.map(
                analyzer.extract_requirements, batch
            ))
        
        all_requirements.extend(batch_results)
    
    return all_requirements
```

---

## Security Considerations

### 1. Classification Level Enforcement

```python
# Ensure proper classification handling
class SecureARMSDocumentAnalyzer(ARMSDocumentAnalyzer):
    def __init__(self, user_clearance: str):
        super().__init__()
        self.user_clearance = user_clearance
        self.classification_manager = ClassificationManager()
    
    def extract_requirements(self, document_path: str) -> List[Requirement]:
        requirements = super().extract_requirements(document_path)
        
        # Filter based on user clearance
        accessible_requirements = []
        for req in requirements:
            if self.classification_manager.can_access(
                self.user_clearance, req.classification
            ):
                accessible_requirements.append(req)
        
        return accessible_requirements
```

### 2. Audit Logging

```python
# Log all integration activities
import logging
from datetime import datetime

class AuditedARMSIntegration:
    def __init__(self):
        self.audit_logger = logging.getLogger("arms_audit")
        self.audit_logger.setLevel(logging.INFO)
    
    def log_activity(self, user: str, action: str, details: dict):
        """Log user activity for audit purposes"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "user": user,
            "action": action,
            "details": details,
            "ip_address": self._get_client_ip()
        }
        
        self.audit_logger.info(f"ARMS Activity: {log_entry}")
```

---

## Migration Guide

### 1. From Existing docsIT

```python
# Migrate existing documents to ARMS
from docsit.core import DocumentManager
from docsit.rmf.integration import ARMSDocumentAnalyzer

def migrate_existing_documents():
    """Migrate existing docsIT documents to ARMS"""
    
    # Get existing documents
    doc_manager = DocumentManager()
    existing_docs = doc_manager.list_documents()
    
    # Initialize ARMS analyzer
    arms_analyzer = ARMSDocumentAnalyzer()
    
    # Process each document
    for doc in existing_docs:
        try:
            # Extract requirements
            requirements = arms_analyzer.extract_requirements(doc.path)
            
            # Update document metadata
            doc.metadata["arms_requirements_count"] = len(requirements)
            doc.metadata["arms_migrated"] = True
            doc.metadata["arms_migration_date"] = datetime.utcnow().isoformat()
            
            # Save updated document
            doc_manager.update_document(doc.id, doc)
            
            print(f"Migrated document: {doc.title}")
            
        except Exception as e:
            print(f"Failed to migrate {doc.title}: {e}")
```

### 2. Data Validation

```python
# Validate migrated data
def validate_migration():
    """Validate that migration was successful"""
    
    from docsit.rmf.database import KnowledgeGraphEngine
    
    kg_engine = KnowledgeGraphEngine()
    
    # Check requirement count
    requirement_count = kg_engine.count_nodes("Requirement")
    print(f"Total requirements in ARMS: {requirement_count}")
    
    # Check relationships
    relationship_count = kg_engine.count_relationships()
    print(f"Total relationships: {relationship_count}")
    
    # Check security controls
    control_count = kg_engine.count_nodes("SecurityControl")
    print(f"Total security controls: {control_count}")
    
    # Verify data integrity
    integrity_check = kg_engine.verify_data_integrity()
    print(f"Data integrity: {integrity_check}")
```

---

## Support and Resources

### Documentation
- **ARMS User Guide**: `docs/arms_user_guide.md`
- **RMF Integration Guide**: `docs/rmf_integration.md`
- **API Reference**: `docs/api_reference.md`

### Contact
- **Integration Support**: integration@docsit.com
- **Technical Issues**: support@docsit.com

---

**Version**: 1.0.0  
**Last Updated**: December 2024
