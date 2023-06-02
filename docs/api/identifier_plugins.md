# Identifier Plugins

You have a few options to implement a stack identification plugin:

## Inherit from `IdentifierPlugin` abstract class
Use this option if you want the flexibility to implement your own logic for the whole
process of identifying a stack. You will need to implement the `get_project_type` and
`identify_specific_stack` methods.

## Inherit from `FilesAndFoldersIdentifierPlugin` abstract class
Use this option if you don't want to implement the process of looking for the metadata
and source files of your stack. Instead of `identify_specific_stack`, implement the
`get_project_type` and `get_projects_from_metadata` methods. You don't have to look for
metadata and source files, but you still have to implement the logic to parse the metadata
that might be scattered across several files, construct an intermediate representation of
it, perform any necessary transformations, and finally return all the found stacks.

## Inherit from `SimpleFilesAndFoldersIdentifierPlugin` abstract class
Use this option if your stack has just a simple metadata file, structure, and you don't need
complicated transformations. You just implement the `load_metadata_object` method, parse the
metadata file, and return the stack.

:::core.stack_identifiers
    options:
        show_root_toc_entry: false
