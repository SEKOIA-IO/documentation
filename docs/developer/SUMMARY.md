# Table of contents

* [Sekoia API documentation](README.md)
* [Tutorials](tutorials/README.md)
  * [Filtering](tutorials/filtering.md)
  * [Create a SIGMA rule](tutorials/create_sigma_rule.md)
  * [Search events](tutorials/search_events.md)
  * [Search for rules](tutorials/search_rules.md)
* ```yaml
  type: builtin:openapi
  props:
    models: true
    downloadLink: true
    grouping: by-tag
  dependencies:
    spec:
      ref:
        kind: openapi
        spec: FullAPI
  ```
