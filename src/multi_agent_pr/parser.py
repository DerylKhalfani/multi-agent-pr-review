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

    # print(normalized_nb)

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

                    if "image/png" in output.data:
                        output_dict.update({"image": trim_text("exists")})
                    
                    if "text/plain" in output.data:
                        output_dict.update({"data": trim_text(output.data['text/plain'])})

                    else:
                        output_dict.update({"data": f"[no text, only: {list(output.data)}]"})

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
    # test_sample = parse_notebook("test_notebook/test_sample.ipynb")
    # out_of_order = parse_notebook("test_notebook/out_of_order.ipynb")
    charts = parse_notebook("test_notebook/charts.ipynb")

    # print(notebook_list[0])
    # print(out_of_order)
    print()
    print(charts)
    
    






