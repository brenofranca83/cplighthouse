# Identifier Process Plugin

It might be useful to track the process of identification of a stack. You might track it to provide feedback on the screen to the user, you might incrementally save information about each identified stack along the way (you want to do that if you have a huge repository) on a database, or your on file system, or even send it to a webserver.

**To implement this plugin, you need:**

- Implement a class that inherits from **cplighthouse.core.stack_identifiers.IdentificationProcessPlugin** abstract class;
- You class should be anywhere under **cplighthouse.plugins**;
- YOU. ARE. DONE.

**Let the plugin system do the rest for you:**

- You don't have to do anything else, the dynamic loader will find it and load it for you;
- You don't need to instantiate the class, the dynamic loader will do it for you;
- You can implement a constructor, just don't pass it any arguments, as the dynamic loader doesn't have a way to figure it that out (yet).

:::core.stack_identifiers.IdentificationProcessPlugin
    options:
        show_root_heading: true
        show_root_toc_entry: true
        show_root_full_path: false
        members_order: source
