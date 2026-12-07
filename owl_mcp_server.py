from mcp.server.mcpserver import MCPServer
import owlplanner as owl

mcp = MCPServer("owl-retirement-planner")

@mcp.tool()
def run_owl_case(toml_path: str, objective: str = "maxSpending") -> str:
    """Load an Owl TOML case file, solve optimal Roth conversions/withdrawals ('maxSpending' or 'maxBequest'), and return summary metrics."""
    plan = owl.readConfig(toml_path)
    plan.solve(objective)
    return str(plan.summaryString())

if __name__ == "__main__":
    mcp.run()