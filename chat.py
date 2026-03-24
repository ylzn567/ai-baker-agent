import code
from smolagents import OpenAIModel,ToolCallingAgent, CodeAgent, DuckDuckGoSearchTool, FinalAnswerTool, InferenceClientModel, load_tool, tool
from openai import OpenAI

@tool
def get_ingredient_weight_for_cup(ingredient: str) -> float:
    """Returns the weight of a given ingredient in grams.

    Args:
        ingredient: Ingredient name (e.g., flour, sugar, butter).
    """
    weights = {
        "flour": 120,
        "sugar": 200,
        "butter": 227,
        "milk": 240,
        "water": 240
    }
    return weights.get(ingredient.lower(), 0)

@tool
def calculate_pan_ratio(original_diameter: int, new_diameter: int) -> float:
    """Calculates the scaling ratio based on the surface area (squared).

    Args:
        original_diameter: The diameter of the recipe's pan (in cm).
        new_diameter: The diameter of the pan you want to use (in cm).
    """
   
    ratio = (new_diameter / original_diameter) ** 2
    return round(ratio, 2)

final_answer=FinalAnswerTool()

model=OpenAIModel(
    model_id="gpt-4.1-mini"
)

agent=ToolCallingAgent(
    model=model,
    tools=[final_answer, get_ingredient_weight_for_cup, calculate_pan_ratio],
    max_steps=5,    
)

agent_code=CodeAgent(
    model=model,
    tools=[final_answer],
    max_steps=5

)

result = agent.run("I have a recipe with 2 cups of flour for a 20cm pan. How many grams of flour do I need for a 26cm pan?")
print(result)


#agent_code
# ╭──────────────────────── New run ─────────────────────────╮
# │                                                          │
# │ I have a recipe with 2 cups of flour for a 20cm pan. How │
# │ many grams of flour do I need for a 26cm pan?            │
# │                                                          │
# ╰─ OpenAIModel - gpt-4.1-mini ─────────────────────────────╯
# ━━━━━━━━━━━━━━━━━━━━━━━━━━ Step 1 ━━━━━━━━━━━━━━━━━━━━━━━━━━
#  ─ Executing parsed code: ───────────────────────────────── 
#   import math                                               
                                                            
#   # Given data                                              
#   flour_cups_20cm = 2                                       
#   pan_diameter_20cm = 20                                    
#   pan_diameter_26cm = 26                                    
                                                            
#   # Conversion from cups to grams (assuming all purpose     
#   flour)                                                    
#   grams_per_cup_flour = 120                                 
                                                            
#   # Calculate the area of both pans (circle area = π *      
#   r^2)                                                      
#   radius_20cm = pan_diameter_20cm / 2                       
#   radius_26cm = pan_diameter_26cm / 2                       
                                                            
#   area_20cm = math.pi * (radius_20cm ** 2)                  
#   area_26cm = math.pi * (radius_26cm ** 2)                  
                                                            
#   # Calculate the ratio of areas                            
#   area_ratio = area_26cm / area_20cm                        
                                                            
#   # Calculate the amount of flour in grams for 20cm pan     
#   flour_grams_20cm = flour_cups_20cm * grams_per_cup_flour  
                                                            
#   # Calculate the amount of flour for 26cm pan              
#   flour_grams_26cm = flour_grams_20cm * area_ratio          
                                                            
#   print(f"Flour needed for 26cm pan in grams:               
#   {flour_grams_26cm}")                                      
#  ────────────────────────────────────────────────────────── 
# Execution logs:
# Flour needed for 26cm pan in grams: 405.59999999999997      

# Out: None
# [Step 1: Duration 14.66 seconds| Input tokens: 2,001 | 
# Output tokens: 376]
# ━━━━━━━━━━━━━━━━━━━━━━━━━━ Step 2 ━━━━━━━━━━━━━━━━━━━━━━━━━━
#  ─ Executing parsed code: ───────────────────────────────── 
#   final_answer(406)                                         
#  ────────────────────────────────────────────────────────── 
# Final answer: 406
# [Step 2: Duration 1.81 seconds| Input tokens: 4,715 | Output
# tokens: 429]
# 406




#code

# ╭──────────────────────────────────────────────────────── New run ─────────────────────────────────────────────────────────╮
# │                                                                                                                          │
# │ I have a recipe with 2 cups of flour for a 20cm pan. How many grams of flour do I need for a 26cm pan?                   │
# │                                                                                                                          │
# ╰─ OpenAIModel - gpt-4.1-mini ─────────────────────────────────────────────────────────────────────────────────────────────╯
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ Step 1 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ╭──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
# │ Calling tool: 'get_ingredient_weight_for_cup' with arguments: {'ingredient': 'flour'}                                    │
# ╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
# ╭──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
# │ Calling tool: 'calculate_pan_ratio' with arguments: {'original_diameter': 20, 'new_diameter': 26}                        │
# ╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
# Observations: 120
# Observations: 1.69
# [Step 1: Duration 4.86 seconds| Input tokens: 1,118 | Output tokens: 59]
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ Step 2 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ╭──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
# │ Calling tool: 'final_answer' with arguments: {'answer': 'For a 26cm pan, you need approximately 1.69 times the amount of │
# │ flour used in the 20cm pan. Since 1 cup of flour weighs 120 grams, 2 cups weigh 240 grams. Therefore, you will need      │
# │ about 1.69 * 240 = 405.6 grams of flour for the 26cm pan.'}                                                              │
# ╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
# Observations: For a 26cm pan, you need approximately 1.69 times the amount of flour used in the 20cm pan. Since 1 cup of 
# flour weighs 120 grams, 2 cups weigh 240 grams. Therefore, you will need about 1.69 * 240 = 405.6 grams of flour for the    
# 26cm pan.
# Final answer: For a 26cm pan, you need approximately 1.69 times the amount of flour used in the 20cm pan. Since 1 cup of 
# flour weighs 120 grams, 2 cups weigh 240 grams. Therefore, you will need about 1.69 * 240 = 405.6 grams of flour for the    
# 26cm pan.
# [Step 2: Duration 2.35 seconds| Input tokens: 2,372 | Output tokens: 146]
# For a 26cm pan, you need approximately 1.69 times the amount of flour used in the 20cm pan. Since 1 cup of
#  flour weighs 120 grams, 2 cups weigh 240 grams. Therefore, you will need about 1.69 * 240 = 405.6 grams of 
# flour for the 26cm pan.