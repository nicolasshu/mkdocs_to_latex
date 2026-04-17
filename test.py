#%%
# %load_ext autoreload
# %autoreload 2

#%%
#%%
import mrkdwn_analysis as md
import utils
from utils import MarkdownFile
from pathlib import Path

root = "/home/nickshu/gitrepos/tmp/mkdocs-material"

root = Path(root)

config_file = root / "mkdocs.yml"

assert root.exists(), f"Root directory '{root}' does not exist"
assert root.is_dir(), f"Root directory '{root}' is not a directory"
assert config_file.exists(), f"Configuration file {config_file} does not exist"

config = utils.load_mkdocs_config(config_file)
nav = config.get("nav")


def handle_file(filepath):
    md_file = MarkdownFile(root / "docs" / filepath)
    return md_file

def handle_list(list_of_contents):
    for content in list_of_contents:
        print(content)
        if isinstance(content, str):
            # Process a single file
            md_file = handle_file(content)

        elif isinstance(content, dict):
            # TODO: I think here has to recurse at an even topper level
            title, values = next(iter(content.items()))
            try:
                if isinstance(values, str):
                    md_file = handle_file(values)

                elif isinstance(values, list):
                    self.handle_list(values)
                else:
                    md_file = handle_single_dict(values)
            except:
                import pdb
                pdb.set_trace()
        print(md_file.title, len(md_file.contents))

def handle_single_dict(content):
    title, filepath = next(iter(content.items()))
    md_file = handle_file(filepath)
    md_file.title = title

    return md_file


#%%
nav

#%%

counter = 0
for section in nav:
    assert len(section) == 1
    section_name, content = next(iter(section.items()))

    # Handle if it's a file path
    if isinstance(content, str):
        md_file = handle_file(content)

    # Handle if it's list
    elif isinstance(content, list):
        md_file = handle_list(content)

    print(md_file.title, len(md_file.contents))
    if counter > 0: break
    counter += 1



#%%
list_of_contents

#%%
md_file.contents


#%%
analyzer = md.MarkdownAnalyzer(file_path)
analyzer.identify_headers()

#%%
