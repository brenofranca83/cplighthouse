"""
Automatically generates documentation for the whole project source code.
Based on the mkdocstrings recipe: https://mkdocstrings.github.io/recipes/

This script will scan the project source code for Python files and generate
a Markdown file for each of them. The files will be placed in the `reference`
folder, and the folder structure will be preserved. The script will also
generate a `SUMMARY.md` file that will be used by MkDocs to generate the
navigation menu. The script will also set the `edit_uri` for each file, so
that the "Edit on Site" link will work. The script will also set the `nav`
option for each file, so that the navigation menu will be displayed on each
page. The script will also set the `members_order` option for each file, so
that the members will be displayed in the order they are defined in the source
code. The script will also set the `show_root_heading` option for each file,
so that the root folder name will not be displayed in the page title. The
script will also set the `show_root_toc_entry` option for each file, so that
the root folder name will not be displayed in the navigation menu. The script
will also set the `show_root_full_path` option for each file, so that the root
folder name will not be displayed in the breadcrumbs.
"""

from pathlib import Path

import mkdocs_gen_files

docs_options = """
    options:
        show_root_heading: false
        show_root_toc_entry: false
        show_root_full_path: false
        members_order: source
"""

nav = mkdocs_gen_files.Nav()
src_folder = Path("cplighthouse")
root_folder = src_folder.parent
for path in sorted(src_folder.rglob("*.py")):
    module_path = path.relative_to(root_folder).with_suffix("")
    doc_path = path.relative_to(root_folder).with_suffix(".md")
    full_doc_path = Path("reference", doc_path)

    parts = tuple(module_path.parts)

    if parts[-1] == "__init__":
        parts = parts[:-1]
    elif parts[-1] == "__main__":
        continue

    nav[parts] = doc_path.as_posix()

    with mkdocs_gen_files.open(full_doc_path, "w") as fd:
        ident = ".".join(parts)
        fd.write(f"::: {ident}")
        fd.write(docs_options)

    mkdocs_gen_files.set_edit_path(full_doc_path, path)

with mkdocs_gen_files.open("reference/SUMMARY.md", "w") as nav_file:
    nav_file.writelines(nav.build_literate_nav())
