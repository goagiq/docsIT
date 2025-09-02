# RMF Compliance Report

**Generated:** {{ report_date.strftime('%Y-%m-%d %H:%M') }}  
**System:** {{ system_name }}  
**Report Period:** {{ report_period }}

## Executive Summary

**Overall Compliance Score:** {{ "%.1f"|format(overall_compliance_score) }}%  
**Risk Level:** {{ overall_risk_level | title }}  
**Authorization Status:** {{ authorization_status | title }}

### Key Findings
- **Compliant Controls:** {{ compliant_controls_count }} / {{ total_controls_count }}
- **Partially Compliant:** {{ partially_compliant_count }}
- **Non-Compliant:** {{ non_compliant_count }}
- **Critical Issues:** {{ critical_issues_count }}

## Compliance by Standard

{% for standard in compliance_by_standard %}
### {{ standard.name | title }}
**Score:** {{ "%.1f"|format(standard.compliance_score) }}%  
**Status:** {{ standard.status | title }}

**Control Families:**
{% for family in standard.control_families %}
- **{{ family.name }}:** {{ "%.1f"|format(family.compliance_score) }}% ({{ family.implemented_count }}/{{ family.total_count }})
{% endfor %}

**Top Issues:**
{% for issue in standard.top_issues[:3] %}
- {{ issue.description }} ({{ issue.severity | title }})
{% endfor %}

---
{% endfor %}

## Security Control Assessment

### Implementation Status Overview
- **Implemented:** {{ implementation_status.implemented }} controls
- **Partially Implemented:** {{ implementation_status.partially_implemented }} controls
- **Not Implemented:** {{ implementation_status.not_implemented }} controls
- **Effective:** {{ implementation_status.effective }} controls

### Control Family Breakdown
{% for family in control_family_breakdown %}
#### {{ family.name }}
- **Total Controls:** {{ family.total_controls }}
- **Implemented:** {{ family.implemented_controls }}
- **Compliance Rate:** {{ "%.1f"|format(family.compliance_rate) }}%

**Key Controls:**
{% for control in family.key_controls[:5] %}
- **{{ control.control_id }}** - {{ control.control_title }}: {{ control.status | title }}
{% endfor %}

---
{% endfor %}

## Risk Assessment Summary

### Current Risk Profile
- **Overall Risk Score:** {{ risk_profile.overall_score }}/10
- **Risk Level:** {{ risk_profile.level | title }}
- **Risk Trend:** {{ risk_profile.trend | title }}

### Risk Distribution
{% for category in risk_distribution %}
- **{{ category.name }}:** {{ category.count }} requirements ({{ "%.1f"|format(category.percentage) }}%)
{% endfor %}

### High-Risk Requirements
{% for req in high_risk_requirements %}
#### {{ req.title }} ({{ req.id }})
- **Risk Score:** {{ req.risk_score }}/10
- **Risk Level:** {{ req.risk_level | title }}
- **Criticality:** {{ req.criticality | title }}
- **Status:** {{ req.status | title }}
- **Next Assessment:** {% if req.next_assessment %}{{ req.next_assessment.strftime('%Y-%m-%d') }}{% else %}Not scheduled{% endif %}

---
{% endfor %}

## Continuous Monitoring Status

### Monitoring Coverage
- **Monitored Requirements:** {{ monitoring_status.monitored_count }}/{{ monitoring_status.total_count }}
- **Active Alerts:** {{ monitoring_status.active_alerts }}
- **Last Monitoring Check:** {{ monitoring_status.last_check.strftime('%Y-%m-%d %H:%M') if monitoring_status.last_check else 'Never' }}

### Alert Summary
{% if monitoring_status.alerts %}
{% for alert in monitoring_status.alerts %}
- **{{ alert.severity | title }}:** {{ alert.message }} ({{ alert.requirement_id }})
{% endfor %}
{% else %}
*No active alerts*
{% endif %}

### Performance Metrics
{% for metric in monitoring_status.performance_metrics %}
- **{{ metric.name }}:** {{ metric.value }} {{ metric.unit }}
{% endfor %}

## Remediation and Action Items

### Critical Actions Required
{% for action in critical_actions %}
#### {{ action.priority | title }} Priority
- **Requirement:** {{ action.requirement_id }} - {{ action.requirement_title }}
- **Issue:** {{ action.issue_description }}
- **Deadline:** {{ action.deadline.strftime('%Y-%m-%d') if action.deadline else 'ASAP' }}
- **Responsible:** {{ action.responsible_party }}
- **Estimated Effort:** {{ action.estimated_effort }}

---
{% endfor %}

### Upcoming Assessments
{% for assessment in upcoming_assessments %}
- **{{ assessment.requirement_id }}** - {{ assessment.requirement_title }}: {{ assessment.date.strftime('%Y-%m-%d') }}
{% endfor %}

## Compliance Trends

### Historical Compliance
{% for period in compliance_trends %}
**{{ period.period }}:** {{ "%.1f"|format(period.compliance_score) }}% ({{ period.change }}{{ "%.1f"|format(period.change_amount) }}%)
{% endfor %}

### Risk Trends
{% for trend in risk_trends %}
**{{ trend.period }}:** {{ trend.risk_score }}/10 ({{ trend.change }}{{ "%.1f"|format(trend.change_amount) }})
{% endfor %}

## Recommendations

### Immediate Actions (Next 30 Days)
{% for rec in immediate_recommendations %}
1. **{{ rec.title }}**
   - **Priority:** {{ rec.priority | title }}
   - **Impact:** {{ rec.impact | title }}
   - **Effort:** {{ rec.effort | title }}
   - **Description:** {{ rec.description }}

{% endfor %}

### Short-term Actions (Next 90 Days)
{% for rec in short_term_recommendations %}
1. **{{ rec.title }}**
   - **Priority:** {{ rec.priority | title }}
   - **Impact:** {{ rec.impact | title }}
   - **Effort:** {{ rec.effort | title }}
   - **Description:** {{ rec.description }}

{% endfor %}

### Long-term Strategic Actions (Next 6-12 Months)
{% for rec in long_term_recommendations %}
1. **{{ rec.title }}**
   - **Priority:** {{ rec.priority | title }}
   - **Impact:** {{ rec.impact | title }}
   - **Effort:** {{ rec.effort | title }}
   - **Description:** {{ rec.description }}

{% endfor %}

## Appendix

### Compliance Standards Details
{% for standard in compliance_standards %}
#### {{ standard.name | title }}
- **Version:** {{ standard.version }}
- **Last Updated:** {{ standard.last_updated.strftime('%Y-%m-%d') if standard.last_updated else 'Unknown' }}
- **Scope:** {{ standard.scope }}
- **Requirements:** {{ standard.requirements_count }} controls

{% endfor %}

### Risk Assessment Methodology
- **Risk Calculation:** {{ risk_methodology.calculation_method }}
- **Scoring Scale:** {{ risk_methodology.scoring_scale }}
- **Assessment Frequency:** {{ risk_methodology.assessment_frequency }}
- **Review Process:** {{ risk_methodology.review_process }}

### Monitoring Configuration
- **Monitoring Frequency:** {{ monitoring_config.frequency }}
- **Alert Thresholds:** {{ monitoring_config.alert_thresholds | join(', ') }}
- **Notification Channels:** {{ monitoring_config.notification_channels | join(', ') }}
- **Escalation Procedures:** {{ monitoring_config.escalation_procedures }}

---

*Generated by docsIT RMF Compliance Engine*  
*Report ID: {{ report_id }}*
