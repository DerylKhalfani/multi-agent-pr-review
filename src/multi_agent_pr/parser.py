import nbformat
from pathlib import Path


def trim_text(text: str) -> str:
    text_lines = text.splitlines()

    line_count = len(text_lines)

    if line_count <= 40:
        return text
    else:
        first_lines = text_lines[:20]
        lines_removed = [f"... {line_count - 40} lines removed ..."]
        last_lines = text_lines[-20:]

        combined_text = first_lines + lines_removed + last_lines

        return "\n".join(combined_text)


def parse_notebook(notebook_path: Path) -> list:

    notebook_list = []

    with open(notebook_path, "r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    changes, normalized_nb = nbformat.validator.normalize(nb)

    for index, content in enumerate(normalized_nb.cells):
        notebook_dict = {}
        # print("cell type", content.cell_type)
        notebook_dict.update({"cell_type": content.cell_type})
        notebook_dict.update({"cell_id": index})
        notebook_dict.update({"source": content.source})

        if content.cell_type == "code":
            # print("Execution count", content.execution_count)
            notebook_dict.update({"execution_count": content.execution_count})

            output_list = []

            for index_output, output in enumerate(content.outputs):
                output_dict = {}
                output_dict.update({"output_type": output.output_type})
                # print(output, "----")
    
                if output.output_type == "stream":
                    # print("Text:", output.text)
                    output_dict.update({"text": trim_text(output.text)})
                elif output.output_type == "execute_result" or output.output_type == "display_data":
                    # print("Data:", output.data['text/plain'])
                    output_dict.update({"data": trim_text(output.data['text/plain'])})
                elif output.output_type == "error":
                    # print("Error name:", output.ename)
                    output_dict.update({"error_name": output.ename})
                    # print("Error:", output.evalue)
                    output_dict.update({"error": output.evalue})

                output_list.append(output_dict)

            notebook_dict.update({"outputs": output_list})

        notebook_list.append(notebook_dict)

    return notebook_list







if __name__ == "__main__":
    notebook_list = parse_notebook("test_notebook/test_sample.ipynb")

    print(notebook_list)
    
    






