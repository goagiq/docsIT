# {{ requirement.title }}

**ID:** {{ requirement.id }}  
**Priority:** {{ requirement.priority | title }}  
**Classification:** {{ requirement.classification | title }}  
**Criticality:** {{ requirement.operational_criticality | title }}

## Overview

{{ requirement.description }}

## Security Information

### Security Categorization
{% if requirement.security_categorization %}
- **Confidentiality Impact:** {{ requirement.security_categorization.confidentiality_level | title }}
- **Integrity Impact:** {{ requirement.security_categorization.integrity_level | title }}
- **Availability Impact:** {{ requirement.security_categorization.availability_level | title }}
- **Overall Impact:** {{ requirement.security_categorization.overall_impact | title }}
- **Categorized By:** {{ requirement.security_categorization.categorized_by }}
- **Categorization Date:** {{ requirement.security_categorization.categorization_date.strftime('%Y-%m-%d') }}
- **Justification:** {{ requirement.security_categorization.justification }}
{% else %}
*Security categorization not yet completed*
{% endif %}

### Security Controls
{% if requirement.security_controls %}
{% for control in requirement.security_controls %}
#### {{ control.control_id }} - {{ control.control_title }}
- **Family:** {{ control.control_family }}
- **Status:** {{ control.implementation_status | title }}
- **Implementation Date:** {% if control.implementation_date %}{{ control.implementation_date.strftime('%Y-%m-%d') }}{% else %}Not implemented{% endif %}
- **Last Assessment:** {% if control.last_assessment_date %}{{ control.last_assessment_date.strftime('%Y-%m-%d') }}{% else %}Not assessed{% endif %}
- **Next Assessment:** {% if control.next_assessment_date %}{{ control.next_assessment_date.strftime('%Y-%m-%d') }}{% else %}Not scheduled{% endif %}

{% if control.assessment_results %}
**Assessment Results:**
{% for result in control.assessment_results %}
- **Date:** {{ result.assessment_date.strftime('%Y-%m-%d') }}
- **Assessor:** {{ result.assessor }}
- **Result:** {{ result.result }}
- **Findings:** {{ result.findings | join(', ') }}
- **Recommendations:** {{ result.recommendations | join(', ') }}
{% if result.remediation_plan %}- **Remediation Plan:** {{ result.remediation_plan }}{% endif %}
{% endfor %}
{% endif %}

{% if control.remediation_plan %}- **Remediation Plan:** {{ control.remediation_plan }}{% endif %}
{% if control.risk_mitigation %}- **Risk Mitigation:** {{ control.risk_mitigation }}{% endif %}

---
{% endfor %}
{% else %}
*No security controls assigned*
{% endif %}

### Privacy Controls
{% if requirement.privacy_controls %}
{% for control in requirement.privacy_controls %}
#### {{ control.control_id }} - {{ control.control_title }}
- **Status:** {{ control.implementation_status | title }}
{% if control.privacy_impact_assessment %}- **Privacy Impact Assessment:** {{ control.privacy_impact_assessment }}{% endif %}
{% if control.data_handling_procedures %}- **Data Handling Procedures:** {{ control.data_handling_procedures | join(', ') }}{% endif %}

---
{% endfor %}
{% else %}
*No privacy controls assigned*
{% endif %}

## Risk Assessment
{% if requirement.risk_assessment %}
- **Risk Score:** {{ requirement.risk_assessment.risk_score }}/10
- **Risk Level:** {{ requirement.risk_assessment.risk_level | title }}
- **Likelihood:** {{ "%.1f"|format(requirement.risk_assessment.likelihood * 100) }}%
- **Trend:** {{ requirement.risk_assessment.risk_trend | title }}
- **Assessor:** {{ requirement.risk_assessment.assessor }}
- **Assessment Date:** {{ requirement.risk_assessment.assessment_date.strftime('%Y-%m-%d') }}

**Impact Assessment:**
{{ requirement.risk_assessment.impact_assessment }}

{% if requirement.risk_assessment.threat_actors %}
**Threat Actors:**
{% for actor in requirement.risk_assessment.threat_actors %}
- {{ actor }}
{% endfor %}
{% endif %}

{% if requirement.risk_assessment.vulnerabilities %}
**Vulnerabilities:**
{% for vuln in requirement.risk_assessment.vulnerabilities %}
- {{ vuln }}
{% endfor %}
{% endif %}

{% if requirement.risk_assessment.predicted_risk %}
**Predicted Risk:** {{ requirement.risk_assessment.predicted_risk }}/10
{% endif %}

{% if requirement.risk_assessment.confidence_interval %}
**Confidence Interval:** {{ requirement.risk_assessment.confidence_interval[0] | round(1) }} - {{ requirement.risk_assessment.confidence_interval[1] | round(1) }}
{% endif %}

**Next Assessment:** {% if requirement.risk_assessment.next_assessment_date %}{{ requirement.risk_assessment.next_assessment_date.strftime('%Y-%m-%d') }}{% else %}Not scheduled{% endif %}
{% else %}
*Risk assessment not yet completed*
{% endif %}

## Authorization Status

**Current Status:** {{ requirement.authorization_status | title }}

## Continuous Monitoring
{% if requirement.continuous_monitoring %}
- **Monitoring Enabled:** {{ requirement.continuous_monitoring.monitoring_enabled | title }}
- **Frequency:** {{ requirement.continuous_monitoring.monitoring_frequency | title }}
- **Status:** {{ requirement.continuous_monitoring.monitoring_status | title }}
- **Last Check:** {% if requirement.continuous_monitoring.last_monitoring_check %}{{ requirement.continuous_monitoring.last_monitoring_check.strftime('%Y-%m-%d %H:%M') }}{% else %}Never{% endif %}
- **Next Check:** {% if requirement.continuous_monitoring.next_monitoring_check %}{{ requirement.continuous_monitoring.next_monitoring_check.strftime('%Y-%m-%d %H:%M') }}{% else %}Not scheduled{% endif %}

{% if requirement.continuous_monitoring.monitoring_metrics %}
**Monitoring Metrics:**
{% for metric in requirement.continuous_monitoring.monitoring_metrics %}
- {{ metric }}
{% endfor %}
{% endif %}

{% if requirement.continuous_monitoring.alert_thresholds %}
**Alert Thresholds:**
{% for metric, threshold in requirement.continuous_monitoring.alert_thresholds.items() %}
- {{ metric }}: {{ threshold }}
{% endfor %}
{% endif %}
{% else %}
*Continuous monitoring not configured*
{% endif %}

## Operational Context
{% if requirement.operational_context %}
- **Mission Area:** {{ requirement.operational_context.mission_area }}
- **Operational Unit:** {{ requirement.operational_context.operational_unit }}
- **Operational Tempo:** {{ requirement.operational_context.operational_tempo }}
- **Deployment Environment:** {{ requirement.operational_context.deployment_environment }}

{% if requirement.operational_context.critical_functions %}
**Critical Functions:**
{% for function in requirement.operational_context.critical_functions %}
- {{ function }}
{% endfor %}
{% endif %}
{% else %}
*Operational context not defined*
{% endif %}

## Stakeholders
{% if requirement.stakeholders %}
{% for stakeholder in requirement.stakeholders %}
### {{ stakeholder.name }} ({{ stakeholder.role }})
- **Clearance Level:** {{ stakeholder.clearance_level | title }}
- **Contact:** {{ stakeholder.contact_info | join(', ') }}
- **Responsibilities:**
{% for resp in stakeholder.responsibilities %}
  - {{ resp }}
{% endfor %}

---
{% endfor %}
{% else %}
*No stakeholders assigned*
{% endif %}

## Dependencies and Conflicts

{% if requirement.dependencies %}
**Dependencies:**
{% for dep_id in requirement.dependencies %}
- {{ dep_id }}
{% endfor %}
{% else %}
*No dependencies*
{% endif %}

{% if requirement.conflicts %}
**Conflicts:**
{% for conflict_id in requirement.conflicts %}
- {{ conflict_id }}
{% endfor %}
{% else %}
*No conflicts identified*
{% endif %}

## Version History
{% if requirement.version_history %}
{% for version in requirement.version_history %}
### Version {{ version.version_number }}
- **Date:** {{ version.created_date.strftime('%Y-%m-%d') }}
- **Created By:** {{ version.created_by }}
- **Change Description:** {{ version.change_description }}
- **Security Impact:** {{ version.security_impact }}
- **Approval Status:** {{ version.approval_status }}

---
{% endfor %}
{% else %}
*No version history*
{% endif %}

## Metadata

**Created:** {{ requirement.created_date.strftime('%Y-%m-%d %H:%M') }}  
**Modified:** {{ requirement.modified_date.strftime('%Y-%m-%d %H:%M') }}

{% if requirement.tags %}
**Tags:** {{ requirement.tags | join(', ') }}
{% endif %}

{% if requirement.external_references %}
**External References:**
{% for ref_type, ref_url in requirement.external_references.items() %}
- **{{ ref_type }}:** {{ ref_url }}
{% endfor %}
{% endif %}

{% if requirement.notes %}
**Notes:**
{{ requirement.notes }}
{% endif %}

---

*Generated by docsIT RMF Integration*
