from multi_agent_pr.parser import parse_notebook
from multi_agent_pr.llm import call_model
from multi_agent_pr.config import reviewer_model
from multi_agent_pr.prompt import reviewer_instruction_prompt


def build_prompt(notebook_path: str):

    notebook_list = parse_notebook(notebook_path=notebook_path)

    final_prompt = ""

    for cell in notebook_list:
        per_cell = f"""
            Cell type: {cell["cell_type"]}\n
            Cell id: {cell["cell_id"]}\n
            Source code: {cell["source"]}\n
            
            """

        if cell["cell_type"] == "code":
            per_cell += f"Execution count: {cell["execution_count"]}\n"

        for output in cell.get("outputs", []):
            per_cell += f"Output type: {output["output_type"]}\n"
            

            if output["output_type"] == "stream":
                per_cell += f"Text: {output["text"]}\n"

            elif output["output_type"] == "execute_result" or output["output_type"] == "display_data":
                per_cell += f"Data: {output["data"]}\n"

            elif output["output_type"] == "error":
                per_cell += f"Error_name: {output["error_name"]}\n"
                per_cell += f"Error: {output["error"]}\n"

        final_prompt += per_cell

    return final_prompt


if __name__ == "__main__":
    # print(build_prompt("test_notebook/test_sample.ipynb")) 
    # print()
    # build_prompt("test_notebook/out_of_order.ipynb")
    # print()
    # build_prompt("test_notebook/charts.ipynb")

    prompt = build_prompt("test_notebook/out_of_order.ipynb")
    model_output = call_model(prompt, instruction_prompt=reviewer_instruction_prompt, model_choice=reviewer_model)

    print(model_output)

