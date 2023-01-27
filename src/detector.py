from xml.dom.minidom import parseString


def parse_asp_net_dependencies(csproj_content):
    document = parseString(csproj_content)
    packages = [
        package.getAttribute("Include")
        for item in document.documentElement.childNodes
        if item.localName == "ItemGroup"
        for package in item.childNodes
        if package.localName == "PackageReference"
    ]
    return packages


def detect_stack(folder: str) -> str:
    """
    detect the tech stacks present in a folder
    """
    return folder
