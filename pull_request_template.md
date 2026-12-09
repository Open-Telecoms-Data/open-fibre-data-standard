**Related issues**

<!-- Add links to related issues here. If you want an issue to be automatically closed when the PR is merged, use keywords (https://docs.github.com/en/issues/tracking-your-work-with-issues/linking-a-pull-request-to-an-issue#linking-a-pull-request-to-an-issue-using-a-keyword) -->

**Description**

<!-- If the changes in the PR are not sufficiently explained by the related issues and commit messages, add a description here -->

**Merge checklist**

<!-- Complete the checklist before requesting a review. For more information, see the contributing workflow in the development handbook: https://ofds-standard-development-handbook.readthedocs.io/en/latest/standard/contributing.html#workflow -->

- [ ] Update the changelog ([style guide](https://ofds-standard-development-handbook.readthedocs.io/en/latest/style/changelog_style_guide.html))
- [ ] Run `python manage.py pre-commit` to update derived files, and commit the changes ([additional processing](https://ofds-standard-development-handbook.readthedocs.io/en/latest/technical/additional_processing.html#managepy-pre-commit))

If you added a definition to `network-schema.json`:

- [ ] Add the necessary [custom keywords for extracting the logical data model](https://ofds-standard-development-handbook.readthedocs.io/en/latest/standard/schema.html#custom-keywords-for-extracting-the-logical-data-model).
- [ ] Add a subheading for the definition in `docs/reference/data_formats/json/network_schema.md`.
- [ ] If the definition is an entity in the logical data model:
  - [ ] Add a subheading for it in `docs/reference/data_model/index.md`.
  - [ ] Add it to the `class` lines in `update_data_model_docs()` in `manage.py`, so that it is styled in the data model diagram.

If you added a foreign-key or many-to-many property to `network-schema.json`:

- [ ] Add the necessary [custom keywords for extracting the logical data model](https://ofds-standard-development-handbook.readthedocs.io/en/latest/standard/schema.html#custom-keywords-for-extracting-the-logical-data-model).
- [ ] Add an entry for it to `MAPPING_FOREIGN_KEY_NAMES_TO_LAYERS` or `MAPPING_MANY_TO_MANY_KEY_NAMES_TO_LAYERS` in `schema/data_formats/geopackage/buildofdsgeopackage.py`.

If the changes add or rename a GeoPackage table:

- [ ] Update `ignoreTables` in `docs/reference/data_formats/geopackage/geopackage.yaml`.
- [ ] Update the `class` lines in the GeoPackage diagram footer in `manage.py`.

If there are changes to `network-schema.json`, `network-package-schema.json`, `docs/reference/data_formats/json/` or `docs/guidance/publication.md#how-to-publish-large-networks`:

- [ ] Update the relevant manually authored examples in `examples/json`.

If you used a validation keyword, type or format that is not [already used in the schema](https://ofds-standard-development-handbook.readthedocs.io/en/latest/standard/schema.html#json-schema-usage):

- [ ] Update the list of validation keywords, types or formats in [JSON Schema usage](https://ofds-standard-development-handbook.readthedocs.io/en/latest/standard/schema.html#json-schema-usage).
- [ ] Add a field that fails validation against the new keyword, type or format to `examples/json/network-package-invalid.json`.
- [ ] Check that [OFDS CoVE](https://ofds.cove.opendataservices.coop/) reports an appropriate validation error.

If you added a normative rule that is not encoded in JSON Schema:

- [ ] Update the list of [other normative rules](https://ofds-standard-development-handbook.readthedocs.io/en/latest/standard/schema.html#other-normative-rules).
- [ ] Add a field that does not conform to the rule to `examples/json/network-package-additional-checks.json`.
- [ ] Open a [new issue](https://github.com/Open-Telecoms-Data/lib-cove-ofds/issues/new/choose) to add an additional check to Lib Cove OFDS.
