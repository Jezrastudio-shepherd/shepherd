import subprocess
from pydantic import BaseModel

blueprint = ""
blueprint_recipes: list[str] = []

class JustRecipe(BaseModel):
    recipe: str
    exit_code: int
    stdout: str

def run_recipe(recipe) -> JustRecipe:
    result = subprocess.run(
        ["just", recipe],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    return JustRecipe(
        recipe=recipe,
        exit_code=result.returncode,
        stdout=result.stdout
    )

def write_run_log(recipe_results: list[JustRecipe]) -> None:
    # todo write to a model instance that tracks generation runs
    pass

def exit_on_failure():
    # tell copier the task failed
    raise SystemExit(1)

def main():
    recipe_results: list[JustRecipe] = []
    for recipe in blueprint_recipes:
        recipe_result = run_recipe(recipe)
        recipe_results.append(recipe_result)
        if recipe_result.exit_code != 0:
            break

    write_run_log(recipe_results)

    last_recipe_exit_code = recipe_results[-1].exit_code
    if last_recipe_exit_code != 0:
        exit_on_failure()

if __name__ == "__main__":
    main()