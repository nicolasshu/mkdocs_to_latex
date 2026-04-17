from pathlib import Path

class MarkdownFile:
    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.title = None

        # Check to see if file exists
        assert self.filepath.exists(), f"File '{self.filepath}' does not exist"

        # Read file
        self.read_markdown_file()

        # If it has headers, update title and split it from contents
        self.split_headers_from_contents(self.content)

    def contain_headers(self, md_content: str):
        return "---\n" in md_content and md_content.startswith('---')

    def split_headers_from_contents(self, content):
        if self.contain_headers(content):
            # Obtain the headers and content
            _, headers, self.content = content.split("---\n")

            # Obtain the title of file
            for header in headers.split("\n"):
                if header.startswith("title:"):
                    break
            try:
                self.title = header.split("title: ")[1]
            except:
                import pdb
                pdb.set_trace()

    def read_markdown_file(self):
        with open(self.filepath, "r") as f:
            self.content = f.read()

    @property
    def contents(self):
        return self.content
