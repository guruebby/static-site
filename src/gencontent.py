
import os
from markdown_blocks import markdown_to_html_node

def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise Exception("no h1 title found")

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as f:
        markdown = f.read()
    with open(template_path, "r") as f:
        template = f.read()
    html_content = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    full_html = template.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", html_content)

    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    dest_dir = os.path.dirname(dest_path)
    if dest_dir != "":
        os.makedirs(dest_dir, exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(full_html)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    entries = os.listdir(dir_path_content)
    
    for name in entries:
        child_path = os.path.join(dir_path_content, name)
        
        if os.path.isfile(child_path) and child_path.endswith(".md"):
            filename = os.path.basename(child_path)
            name_only, _ = os.path.splitext(filename)
            html_filename = name_only + ".html"

            dest_path = os.path.join(dest_dir_path, html_filename)
            generate_page(child_path, template_path, dest_path, basepath)
        else:
            child_dest_dir = os.path.join(dest_dir_path, name)
            os.makedirs(child_dest_dir, exist_ok=True)
            generate_pages_recursive(child_path, template_path, child_dest_dir, basepath)
