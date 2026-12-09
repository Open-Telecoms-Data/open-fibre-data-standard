<!-- docs-type: reference https://diataxis.fr/reference/ -->

# CSV

This page describes the CSV publication format. It explains the structure and naming conventions of the [tables](#tables) and [columns](#columns), and the representation of [relationships](#relationships) and [location data](#location-data). The [table reference](#table-reference) provides a complete list of the tables, columns and relationships. Example CSV files and blank templates are provided for each table.

## Tables

The `networks` table has one row for each network. Each entity that a network can have many of, such as nodes or spans, has its own table, known as a child table: for example, `nodes`. Where an entity can have many of something else, such as a node's network providers, that also has its own child table: for example, `nodes_networkProviders`.

## Columns

Columns start with a prefix showing which entity they describe, such as `nodes/0/` for a node or `phases/0/funders/0/` for a phase's funder. Columns without a prefix describe the network itself.

In every table, the `id` column holds the identifier of the network that the row belongs to, not the identifier of the entity the row describes. An entity's identifier is its prefix followed by `id`, for example `nodes/0/id`.

Where a column can hold more than one value, such as an organisation's roles, the values are separated with semicolons, for example `transmissionMediumOwner;supportingInfrastructureOwner`.

::::{dropdown} Why do column names look like `nodes/0/id`?

The CSV format is derived from the [JSON format](json/index.md). Each CSV column name describes where its values belong in the JSON format. For example, `nodes/0/id` means the `id` of a node in the `nodes` array. The `0` signifies that a column holds an attribute of an item in an array, with each row representing a different item.

Naming columns this way means that tools such as [CoVE](https://ofds.cove.opendataservices.coop/) can convert CSV data to JSON and other formats, and validate it against the schema for the JSON format.

You don't need to understand the JSON format to use the CSV format. However, don't change the column names, or your data won't be converted correctly.

::::

## Relationships

Rows in a child table are related to rows in its parent table by the parent's identifier columns. For example, each row in the `nodes` table includes the network's identifier in `id`, and each row in the `nodes_networkProviders` table includes the network's identifier in `id` and the node's identifier in `nodes/0/id`.

::::{dropdown} Example: a network with two nodes

This example shows a network with two nodes. The network's identifier appears in the `id` column of both tables. Each node's own identifier is in the `nodes/0/id` column.

:::{card} `networks` table

```{csv-table-no-translate}
:header-rows: 1
:widths: auto
:file: ../../../examples/csv/networks.csv
```

:::

:::{card} `nodes` table

```{csv-table-no-translate}
:header-rows: 1
:widths: auto
:file: ../../../examples/csv/nodes.csv
```

:::

::::

Rows can also refer to rows in other tables by holding their identifier. For example, a node's `nodes/0/phase/id` column holds the identifier of a row in the `phases` table, from its `phases/0/id` column.

## Location data

Node locations and span routes are represented using [well-known text (WKT)](https://en.wikipedia.org/wiki/Well-known_text_representation_of_geometry) `POINT` and `LINESTRING` geometries, respectively. For example:

::::{tab-set}

:::{tab-item} Node locations

| nodes/0/location |
| --- |
| POINT (-0.174 5.625) |
| POINT (-1.628 6.711) |

:::

:::{tab-item} Span routes

| spans/0/route |
| --- |
| LINESTRING (-0.173 5.626,-0.178 5.807,-0.112 5.971,-0.211 5.963,-0.321 6.17,-0.488 6.29,-0.56 6.421,-0.752 6.533,-0.867 6.607,-1.101 6.585,-1.304 6.623,-1.461 6.727,-1.628 6.713) |

:::

::::

## Table reference

The CSV format has the following tables, reflecting the structure of the [data model](../data_model/index.md):

```{contents}
---
local: true
```

Each table's section lists the tables it is related to, followed by its columns. References between tables are listed under the table that holds the referencing column. Relationships are described from the table being documented to the related table. For example, 'many-to-one' means that many rows in the table being documented can relate to one row in the related table.

### `networks`

This table is related to the following tables:

- [`nodes`](#nodes): one-to-many by `id`
- [`spans`](#spans): one-to-many by `id`
- [`phases`](#phases): one-to-many by `id`
- [`organisations`](#organisations): one-to-many by `id`
- [`wayleaves`](#wayleaves): one-to-many by `id`
- [`contracts`](#contracts): one-to-many by `id`
- [`links`](#links): one-to-many by `id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/networks.csv) or a [blank template](../../../examples/csv/template/networks.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,identifier,name,website,publisher,publicationDate,collectionDate,crs,accuracy,accuracyDetails,language
:nocrossref:
```

#### `nodes`

This table is related to the following tables:

- [`networks`](#networks): many-to-one by `id`
- [`nodes_internationalConnections`](#nodes_internationalconnections): one-to-many by `nodes/0/id`
- [`nodes_networkProviders`](#nodes_networkproviders): one-to-many by `nodes/0/id`
- [`phases`](#phases): many-to-one by `nodes/0/phase/id`
- [`organisations`](#organisations): many-to-one by `nodes/0/supportingInfrastructure/owner/id`
- [`organisations`](#organisations): many-to-one by `nodes/0/transmissionMediumOwner/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/nodes.csv) or a [blank template](../../../examples/csv/template/nodes.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,nodes/0/id,nodes/0/name,nodes/0/phase,nodes/0/status,nodes/0/location,nodes/0/address,nodes/0/type,nodes/0/supportingInfrastructure,nodes/0/accessPoint,nodes/0/power,nodes/0/technologies,nodes/0/transmissionMediumOwner
:collapse: nodes/0/location
:nocrossref:
```

##### `nodes_internationalConnections`

This table is related to the following tables:

- [`nodes`](#nodes): many-to-one by `nodes/0/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/nodes_internationalConnections.csv) or a [blank template](../../../examples/csv/template/nodes_internationalConnections.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,nodes/0/id,nodes/0/internationalConnections/0/streetAddress,nodes/0/internationalConnections/0/locality,nodes/0/internationalConnections/0/region,nodes/0/internationalConnections/0/postalCode,nodes/0/internationalConnections/0/country
:nocrossref:
```

##### `nodes_networkProviders`

This table is related to the following tables:

- [`nodes`](#nodes): many-to-one by `nodes/0/id`
- [`organisations`](#organisations): many-to-one by `nodes/0/networkProviders/0/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/nodes_networkProviders.csv) or a [blank template](../../../examples/csv/template/nodes_networkProviders.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,nodes/0/id,nodes/0/networkProviders/0/id,nodes/0/networkProviders/0/name
:nocrossref:
```

#### `spans`

This table is related to the following tables:

- [`networks`](#networks): many-to-one by `id`
- [`spans_networkProviders`](#spans_networkproviders): one-to-many by `spans/0/id`
- [`phases`](#phases): many-to-one by `spans/0/phase/id`
- [`nodes`](#nodes): many-to-one by `spans/0/start`
- [`nodes`](#nodes): many-to-one by `spans/0/end`
- [`organisations`](#organisations): many-to-one by `spans/0/transmissionMediumOwner/id`
- [`organisations`](#organisations): many-to-one by `spans/0/supplier/id`
- [`organisations`](#organisations): many-to-one by `spans/0/supportingInfrastructure/owner/id`
- [`wayleaves`](#wayleaves): many-to-many by `spans/0/wayleaves`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/spans.csv) or a [blank template](../../../examples/csv/template/spans.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,spans/0/id,spans/0/name,spans/0/phase,spans/0/status,spans/0/readyForServiceDate,spans/0/start,spans/0/end,spans/0/directed,spans/0/route,spans/0/transmissionMediumOwner,spans/0/supplier,spans/0/transmissionMedium,spans/0/deployment,spans/0/supportingInfrastructure,spans/0/codeployment,spans/0/cableType,spans/0/darkFibre,spans/0/fibreType,spans/0/fibreTypeDetails,spans/0/fibreCount,spans/0/fibreLength,spans/0/technologies,spans/0/capacity,spans/0/capacityDetails,spans/0/wayleaves,spans/0/countries
:collapse: spans/0/route
:nocrossref:
```

##### `spans_networkProviders`

This table is related to the following tables:

- [`spans`](#spans): many-to-one by `spans/0/id`
- [`organisations`](#organisations): many-to-one by `spans/0/networkProviders/0/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/spans_networkProviders.csv) or a [blank template](../../../examples/csv/template/spans_networkProviders.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,spans/0/id,spans/0/networkProviders/0/id,spans/0/networkProviders/0/name
:nocrossref:
```

#### `phases`

This table is related to the following tables:

- [`networks`](#networks): many-to-one by `id`
- [`phases_funders`](#phases_funders): one-to-many by `phases/0/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/phases.csv) or a [blank template](../../../examples/csv/template/phases.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,phases/0/id,phases/0/name,phases/0/description
:nocrossref:
```

##### `phases_funders`

This table is related to the following tables:

- [`phases`](#phases): many-to-one by `phases/0/id`
- [`organisations`](#organisations): many-to-one by `phases/0/funders/0/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/phases_funders.csv) or a [blank template](../../../examples/csv/template/phases_funders.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,phases/0/id,phases/0/funders/0/id,phases/0/funders/0/name
:nocrossref:
```

#### `organisations`

This table is related to the following tables:

- [`networks`](#networks): many-to-one by `id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/organisations.csv) or a [blank template](../../../examples/csv/template/organisations.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,organisations/0/id,organisations/0/name,organisations/0/identifier,organisations/0/country,organisations/0/roles,organisations/0/roleDetails,organisations/0/website,organisations/0/logo
:nocrossref:
```

#### `wayleaves`

This table is related to the following tables:

- [`networks`](#networks): many-to-one by `id`
- [`organisations`](#organisations): many-to-one by `wayleaves/0/grantor/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/wayleaves.csv) or a [blank template](../../../examples/csv/template/wayleaves.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,wayleaves/0/id,wayleaves/0/grantor,wayleaves/0/yearSigned,wayleaves/0/term,wayleaves/0/cost
:nocrossref:
```

#### `contracts`

This table is related to the following tables:

- [`networks`](#networks): many-to-one by `id`
- [`contracts_documents`](#contracts_documents): one-to-many by `contracts/0/id`
- [`contracts_relatedPhases`](#contracts_relatedphases): one-to-many by `contracts/0/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/contracts.csv) or a [blank template](../../../examples/csv/template/contracts.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,contracts/0/id,contracts/0/title,contracts/0/description,contracts/0/type,contracts/0/value,contracts/0/dateSigned
:nocrossref:
```

##### `contracts_documents`

This table is related to the following tables:

- [`contracts`](#contracts): many-to-one by `contracts/0/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/contracts_documents.csv) or a [blank template](../../../examples/csv/template/contracts_documents.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,contracts/0/id,contracts/0/documents/0/title,contracts/0/documents/0/description,contracts/0/documents/0/url,contracts/0/documents/0/format
:nocrossref:
```

##### `contracts_relatedPhases`

This table is related to the following tables:

- [`contracts`](#contracts): many-to-one by `contracts/0/id`
- [`phases`](#phases): many-to-one by `contracts/0/relatedPhases/0/id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/contracts_relatedPhases.csv) or a [blank template](../../../examples/csv/template/contracts_relatedPhases.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,contracts/0/id,contracts/0/relatedPhases/0/id,contracts/0/relatedPhases/0/name
:nocrossref:
```

#### `links`

This table is related to the following tables:

- [`networks`](#networks): many-to-one by `id`

The columns in this table are listed below. You can also download an [example CSV file](../../../examples/csv/links.csv) or a [blank template](../../../examples/csv/template/links.csv) for this table.

```{jsonschema} ../../../_readthedocs/html/network-schema.json
:include: id,links/0/href,links/0/rel
:nocrossref:
```
