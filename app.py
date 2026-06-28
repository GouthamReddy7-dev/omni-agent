from agent import desktopapp
from typing import Annotated
agent=desktopapp()
command=input(">>")
apples="""create a recipe app2 with Recipe Search — Search for recipes by keywords, ingredients, or dietary restrictions.
Recipe Browsing — Browse recipes by category, cuisine, or popularity.
Recipe Details — View detailed information about each recipe, including ingredients, instructions, and nutritional information.Layout
Clean and simple layout with a focus on visual appeal and easy navigation.
Typography
Font pairing: 'Playfair' (serif) for headlines to bring a touch of elegance, 'PT Sans' (sans-serif) for body text to maintain readability.
Iconography
Use clean, outlined icons related to food and cooking.
Animation
Subtle animations for transitions and loading states to enhance user experience. also use images,use colors : Color
Primary color: Light orange (#FFB347) to evoke a sense of warmth and appetite.
 Color
Background color: Very light orange (#FFF3E0), a desaturated shade of the primary color to provide a gentle backdrop.
Color
Background color: Very light orange (#FFF3E0), a desaturated shade of the primary color to provide a gentle backdrop.

"""
response=agent.invoke(command)
print("response : ------->  ",response)