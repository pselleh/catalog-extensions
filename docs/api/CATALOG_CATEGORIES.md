# CBA Catalog Categories

Catalog categories provide a controlled taxonomy for filtering microcourses and certificate programs on the Wagtail catalog.

They are presentation and discovery metadata. They do not replace Open edX subjects, organization-code access policies, promotion campaigns, or enrollment permissions.

## API fields

Every imported microcourse and certificate program contains:

| Field | Type | Purpose |
|---|---|---|
| `primary_catalog_category` | string | Main category used for cards, navigation, and canonical grouping |
| `catalog_categories` | array of strings | All categories under which the product may appear; include the root when assigning a child |
| `catalog_category_details` | array of objects (read-only response) | Assigned active category keys, names, and `parent_key` |

The primary category must also appear in `catalog_categories`.

Example:

```json
{
  "primary_catalog_category": "enterprise-risk-management",
  "catalog_categories": [
    "enterprise-risk-management",
    "risk-analysis-and-assessment"
  ]
}
```

Only active category keys from the controlled taxonomy are valid. Payload validation rejects unknown, empty, or duplicate keys; the actual import also requires active database category records.

## Controlled taxonomy

| Order | Key | Display name |
|---:|---|---|
| 10 | `organizational-resilience` | Organizational Resilience |
| 20 | `enterprise-risk-management` | Enterprise Risk Management |
| 30 | `risk-analysis-and-assessment` | Risk Analysis and Assessment |
| 40 | `risk-intelligence-and-emerging-risk` | Risk Intelligence and Emerging Risk |
| 50 | `business-continuity-and-crisis-management` | Business Continuity and Crisis Management |
| 60 | `leadership-governance-and-oversight` | Leadership, Governance and Oversight |
| 70 | `audit-assurance-and-forensics` | Audit, Assurance and Forensics |
| 80 | `sector-specific-enterprise-risk-management` | Sector-Specific Enterprise Risk Management |
| 90 | `strategic-environmental-and-threat-analysis` | Strategic, Environmental and Threat Analysis |
| 100 | `quality-and-integrated-management-systems` | Quality and Integrated Management Systems |
| 110 | `workforce-development` | Workforce Development |

## Wagtail filtering

Public catalog requests may filter courses and programs using the `catalog_category` query parameter:

```text
GET /api/cba/v1/courses/?catalog_category=enterprise-risk-management
GET /api/cba/v1/programs/?catalog_category=enterprise-risk-management
```

The authenticated internal endpoints support the same parameter:

```text
GET /api/cba/v1/internal/courses/?catalog_category=enterprise-risk-management
GET /api/cba/v1/internal/programs/?catalog_category=enterprise-risk-management
```

A category filter does not bypass catalog visibility or access controls. Public endpoints continue to exclude hidden products. Internal endpoints continue to require the restricted-catalog permission.

Wagtail should use the category keys returned by Discovery and map them to the approved display labels. Wagtail must not invent new taxonomy keys.

## Bulk-import requirements

Both category fields are required on every microcourse and certificate-program record:

```json
{
  "primary_catalog_category": "organizational-resilience",
  "catalog_categories": [
    "organizational-resilience",
    "business-continuity-and-crisis-management"
  ]
}
```

The importer validates:

1. Both category fields are present.
2. `primary_catalog_category` is a non-empty string.
3. `catalog_categories` is a non-empty array of unique strings.
4. The primary category appears in the category array.
5. Every category key exists.
6. Every referenced category is active.

A successful import replaces the product's existing category relationships with those supplied in the import file.

## Administrative changes

Categories are seeded through the Catalog Extensions migrations and can be reviewed in Django administration.

A category referenced by existing products is protected from accidental deletion. Deactivate obsolete categories instead of deleting them.

## Relationship to access and promotions

Catalog categories describe what subject area a product belongs to.

Access policies determine who may discover or enroll in a product.

Promotion campaigns determine what capacity, date window, or discount applies to an eligible enrollment.

These concerns remain independent. Public and restricted products may use any approved catalog category without changing their access rules.

## Workforce Development and Proficiency Bench

Use the following catalog metadata for workforce-development products:

```json
{
  "primary_catalog_category": "workforce-development",
  "catalog_categories": ["workforce-development", "workplace-professionalism"]
}
```

The additive migration `0010_seed_workforce_development` creates or activates the category. Apply it before importing catalog records. A rollback does not delete the category or its existing product relationships.

For the grant-funded Proficiency Bench certificate program, use CBA as the organization and owning organization. Individual courses are not independently purchasable: `standalone_enrollment_allowed=false`, `price=null`, and `currency="USD"`. The certificate program itself is free to admitted participants through grant funding: program `price="0.00"`, `currency="USD"`, `microcourse_price=null`. Participants receive an organization code from the approved program administrator. Use https://veteranaccelerator.com/ as the sole public destination for information and participation; no separate waitlist path, paid checkout, public self-enrollment, or promise of admission. Null individual course price is not a free standalone enrollment offer.

The 47 taught-course descriptions can use public catalog visibility and public discovery scope while standalone enrollment remains disabled. The six restricted program components use hidden visibility and program-only scope. A public catalog descriptor does not authorize actual LMS enrollment. Public metadata uses public visibility and public discovery scope with an empty access policy key; actual authorization must occur in the LMS orgcode-enterprise program-grant workflow. Confirm the approved non-secret policy identifier in production; never store actual participant organization codes in catalog data, public pages, repository files, URLs, or logs. If a restricted Discovery record uses organization_code scope, it must use hidden visibility and a nonempty policy key in the current importer; use public marketing metadata separately rather than weakening authorization. Verify the code grants the correct certificate-program entitlement for every required course, rejects invalid or expired codes, blocks direct unauthenticated or unentitled enrollment, and allows admitted participants to learn. The Wagtail CTA directs only to Veteran Accelerator; do not set publication readiness until these checks pass.

Migration `0011_workforce_subcategories` adds a nullable, protected parent relation and seeds these five active subordinate categories:

- Workplace Professionalism (`workplace-professionalism`)
- Professional Skills (`professional-skills`)
- Teamwork and Collaboration (`teamwork-and-collaboration`)
- Digital Literacy (`digital-literacy`)
- Responsible Use of AI (`responsible-use-of-ai`)

All five keys are valid for import after the migration. Keep the primary category at the root; include `workforce-development` in every category array that includes a Workforce Development child. Multiple children may be assigned. The importer rejects a child without its root and rejects a child as the primary category. This explicit root assignment makes the existing parent filter return all imported child-classified records without altering the existing flat-key filter or visibility rules.

Discover the active taxonomy, including root/child relationships:

```text
GET /api/cba/v1/categories/
GET /api/cba/v1/courses/?catalog_category=workforce-development
GET /api/cba/v1/courses/?catalog_category=workplace-professionalism
GET /api/cba/v1/programs/?catalog_category=responsible-use-of-ai
```

The category endpoint returns count and results, with each result containing key, name, description, display_order and parent_key (null for root categories). The course and program responses continue to return the established string keys plus additive catalog_category_details. Wagtail can group categories by parent_key and pass each selected key to the existing catalog filter. No organization-code plugin changes are required. The Discovery API does not itself enforce LMS enrollment; public display and grant-based authorization must be tested independently.

Apply migrations 0010 and 0011 before enabling the new taxonomy on the catalog or importing the program. Run the catalog extension suite against isolated MySQL before deployment; check all five active children share the parent and verify existing categories and visibility filters are unchanged. Wagtail must consume the taxonomy response to display hierarchical navigation; no Wagtail change is included in this plugin.
