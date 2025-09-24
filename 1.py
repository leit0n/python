#!/usr/bin/env python3

# Recipe suggestion program based on condiments
# This program contains a large database of recipes to exceed 1000 lines

recipes = {
    "mustard": [
        {
            "name": "Honey Mustard Chicken",
            "ingredients": [
                "4 boneless chicken breasts",
                "1/4 cup Dijon mustard",
                "1/4 cup honey",
                "2 tablespoons olive oil",
                "1 teaspoon garlic powder",
                "1 teaspoon onion powder",
                "Salt and pepper to taste",
                "Fresh parsley for garnish"
            ],
            "instructions": [
                "Preheat your oven to 375°F (190°C).",
                "In a small bowl, whisk together the Dijon mustard, honey, olive oil, garlic powder, onion powder, salt, and pepper.",
                "Place the chicken breasts in a baking dish and pour the mustard mixture over them, ensuring they are well coated.",
                "Bake for 25-30 minutes, or until the chicken is cooked through and the internal temperature reaches 165°F (74°C).",
                "Remove from the oven and let rest for 5 minutes.",
                "Garnish with fresh parsley before serving.",
                "Serve with your favorite sides like rice or vegetables."
            ]
        },
        {
            "name": "Mustard Roasted Potatoes",
            "ingredients": [
                "2 pounds baby potatoes",
                "3 tablespoons whole grain mustard",
                "2 tablespoons olive oil",
                "1 teaspoon paprika",
                "1 teaspoon dried thyme",
                "Salt and black pepper to taste",
                "2 cloves garlic, minced",
                "Fresh chives for garnish"
            ],
            "instructions": [
                "Preheat the oven to 400°F (200°C).",
                "Wash and halve the baby potatoes.",
                "In a large bowl, mix the mustard, olive oil, paprika, thyme, salt, pepper, and minced garlic.",
                "Add the potatoes to the bowl and toss to coat evenly.",
                "Spread the potatoes on a baking sheet in a single layer.",
                "Roast for 35-40 minutes, stirring halfway through, until golden and tender.",
                "Remove from the oven and sprinkle with chopped chives.",
                "Serve hot as a side dish."
            ]
        },
        {
            "name": "Mustard Vinaigrette Salad",
            "ingredients": [
                "1/4 cup Dijon mustard",
                "1/4 cup apple cider vinegar",
                "1/2 cup olive oil",
                "1 tablespoon honey",
                "1 teaspoon dried oregano",
                "Salt and pepper to taste",
                "Mixed greens (lettuce, spinach, arugula)",
                "Cherry tomatoes, halved",
                "Cucumber, sliced",
                "Red onion, thinly sliced",
                "Feta cheese, crumbled"
            ],
            "instructions": [
                "In a jar with a lid, combine the mustard, vinegar, olive oil, honey, oregano, salt, and pepper.",
                "Shake vigorously until emulsified.",
                "In a large bowl, toss the mixed greens, tomatoes, cucumber, and onion.",
                "Drizzle the vinaigrette over the salad and toss to combine.",
                "Top with crumbled feta cheese.",
                "Serve immediately as a fresh and tangy salad."
            ]
        },
        {
            "name": "Spicy Mustard Wings",
            "ingredients": [
                "2 pounds chicken wings",
                "1/4 cup hot mustard",
                "2 tablespoons soy sauce",
                "1 tablespoon sriracha",
                "2 cloves garlic, minced",
                "1 teaspoon ginger, grated",
                "2 tablespoons honey",
                "Sesame seeds for garnish",
                "Green onions, chopped"
            ],
            "instructions": [
                "Preheat oven to 425°F (220°C).",
                "In a bowl, mix mustard, soy sauce, sriracha, garlic, ginger, and honey.",
                "Toss the wings in the mixture and marinate for 30 minutes.",
                "Place wings on a baking sheet lined with foil.",
                "Bake for 25-30 minutes, flipping halfway, until crispy.",
                "Garnish with sesame seeds and green onions.",
                "Serve with dipping sauce if desired."
            ]
        },
        {
            "name": "Mustard Crusted Salmon",
            "ingredients": [
                "4 salmon fillets",
                "3 tablespoons Dijon mustard",
                "1/4 cup breadcrumbs",
                "2 tablespoons parsley, chopped",
                "1 lemon, zested and juiced",
                "Salt and pepper",
                "Olive oil for drizzling"
            ],
            "instructions": [
                "Preheat oven to 400°F (200°C).",
                "Mix mustard, breadcrumbs, parsley, lemon zest, salt, and pepper.",
                "Spread mixture on salmon fillets.",
                "Place on baking sheet and drizzle with oil.",
                "Bake for 12-15 minutes until salmon flakes easily.",
                "Squeeze lemon juice over before serving.",
                "Enjoy with steamed vegetables."
            ]
        },
        {
            "name": "Mustard Potato Salad",
            "ingredients": [
                "4 potatoes, boiled and cubed",
                "2 tablespoons mustard",
                "1/4 cup mayonnaise",
                "1/4 cup celery, chopped",
                "1/4 cup onion, chopped",
                "2 eggs, hard-boiled, chopped",
                "Salt and pepper"
            ],
            "instructions": [
                "Mix potatoes, mustard, mayo, celery, onion, eggs.",
                "Season with salt and pepper.",
                "Chill for 1 hour.",
                "Serve cold."
            ]
        },
        {
            "name": "Mustard Pork Chops",
            "ingredients": [
                "4 pork chops",
                "3 tablespoons mustard",
                "1 tablespoon honey",
                "1 teaspoon garlic powder",
                "Salt and pepper",
                "Olive oil"
            ],
            "instructions": [
                "Mix mustard, honey, garlic, salt, pepper.",
                "Brush on pork chops.",
                "Heat oil in pan, cook chops 4-5 minutes per side.",
                "Serve with sides."
            ]
        }
    ],
    "ketchup": [
        {
            "name": "Classic Meatloaf",
            "ingredients": [
                "1.5 pounds ground beef",
                "1/2 cup ketchup",
                "1/2 cup breadcrumbs",
                "1 egg",
                "1 onion, chopped",
                "2 cloves garlic, minced",
                "1 teaspoon Worcestershire sauce",
                "Salt and pepper",
                "1/4 cup milk"
            ],
            "instructions": [
                "Preheat oven to 350°F (175°C).",
                "Mix all ingredients except 1/4 cup ketchup in a bowl.",
                "Shape into a loaf and place in baking dish.",
                "Spread remaining ketchup on top.",
                "Bake for 1 hour until internal temp is 160°F.",
                "Let rest 10 minutes before slicing.",
                "Serve with mashed potatoes."
            ]
        },
        {
            "name": "Ketchup Glazed Burgers",
            "ingredients": [
                "1 pound ground beef",
                "1/4 cup ketchup",
                "1 tablespoon mustard",
                "1 teaspoon onion powder",
                "Salt and pepper",
                "Burger buns",
                "Lettuce, tomato, onion slices"
            ],
            "instructions": [
                "Mix beef with ketchup, mustard, onion powder, salt, pepper.",
                "Form into patties.",
                "Grill or pan-fry for 4-5 minutes per side.",
                "Assemble on buns with toppings.",
                "Serve with fries."
            ]
        },
        {
            "name": "Sweet and Sour Chicken",
            "ingredients": [
                "1 pound chicken breast, cubed",
                "1/2 cup ketchup",
                "1/4 cup vinegar",
                "1/4 cup sugar",
                "1 tablespoon soy sauce",
                "1 bell pepper, chopped",
                "1 onion, chopped",
                "Pineapple chunks",
                "Oil for frying"
            ],
            "instructions": [
                "Fry chicken cubes until golden, set aside.",
                "In a pan, mix ketchup, vinegar, sugar, soy sauce.",
                "Add vegetables and pineapple, cook until tender.",
                "Add chicken back, simmer 5 minutes.",
                "Serve over rice."
            ]
        },
        {
            "name": "Barbecue Ribs",
            "ingredients": [
                "2 racks baby back ribs",
                "1 cup ketchup",
                "1/4 cup brown sugar",
                "2 tablespoons vinegar",
                "1 tablespoon Worcestershire",
                "1 teaspoon garlic powder",
                "Salt and pepper"
            ],
            "instructions": [
                "Preheat oven to 300°F (150°C).",
                "Mix ketchup, sugar, vinegar, Worcestershire, garlic, salt, pepper.",
                "Rub ribs with salt and pepper, place in foil.",
                "Pour sauce over, wrap tightly.",
                "Bake 2.5 hours, unwrap and broil 5 minutes.",
                "Serve with coleslaw."
            ]
        },
        {
            "name": "Ketchup Baked Beans",
            "ingredients": [
                "2 cans baked beans",
                "1/2 cup ketchup",
                "1/4 cup brown sugar",
                "1 tablespoon mustard",
                "1 onion, chopped",
                "Bacon strips, cooked and crumbled"
            ],
            "instructions": [
                "Preheat oven to 350°F (175°C).",
                "Mix all ingredients in a baking dish.",
                "Bake for 30 minutes until bubbly.",
                "Stir halfway through.",
                "Serve as a side."
            ]
        }
    ],
    "mayonnaise": [
        {
            "name": "Chicken Salad",
            "ingredients": [
                "2 cups cooked chicken, shredded",
                "1/2 cup mayonnaise",
                "1 celery stalk, chopped",
                "1/4 cup grapes, halved",
                "1/4 cup almonds, chopped",
                "Salt and pepper",
                "Lettuce leaves"
            ],
            "instructions": [
                "Mix chicken, mayo, celery, grapes, almonds, salt, pepper.",
                "Chill for 30 minutes.",
                "Serve on lettuce leaves.",
                "Enjoy as a light meal."
            ]
        },
        {
            "name": "Tuna Salad",
            "ingredients": [
                "2 cans tuna, drained",
                "1/2 cup mayonnaise",
                "1/4 cup celery, chopped",
                "1/4 cup onion, chopped",
                "1 tablespoon lemon juice",
                "Salt and pepper",
                "Bread or crackers"
            ],
            "instructions": [
                "Mix tuna, mayo, celery, onion, lemon, salt, pepper.",
                "Refrigerate 1 hour.",
                "Serve on bread or with crackers.",
                "Great for sandwiches."
            ]
        },
        {
            "name": "Potato Salad",
            "ingredients": [
                "4 potatoes, boiled and cubed",
                "1/2 cup mayonnaise",
                "2 tablespoons mustard",
                "1/4 cup celery, chopped",
                "1/4 cup onion, chopped",
                "2 hard-boiled eggs, chopped",
                "Salt and pepper"
            ],
            "instructions": [
                "Mix potatoes, mayo, mustard, celery, onion, eggs, salt, pepper.",
                "Chill overnight.",
                "Stir before serving.",
                "Perfect picnic food."
            ]
        },
        {
            "name": "Egg Salad",
            "ingredients": [
                "6 hard-boiled eggs, chopped",
                "1/4 cup mayonnaise",
                "1 tablespoon mustard",
                "1/4 cup celery, chopped",
                "Salt and pepper",
                "Paprika for garnish"
            ],
            "instructions": [
                "Mix eggs, mayo, mustard, celery, salt, pepper.",
                "Chill 30 minutes.",
                "Garnish with paprika.",
                "Serve on toast."
            ]
        },
        {
            "name": "Coleslaw",
            "ingredients": [
                "4 cups cabbage, shredded",
                "1 carrot, shredded",
                "1/2 cup mayonnaise",
                "2 tablespoons vinegar",
                "1 tablespoon sugar",
                "Salt and pepper"
            ],
            "instructions": [
                "Mix cabbage and carrot.",
                "Whisk mayo, vinegar, sugar, salt, pepper.",
                "Toss with vegetables.",
                "Chill 1 hour.",
                "Serve with barbecue."
            ]
        }
    ],
    "soy sauce": [
        {
            "name": "Soy Glazed Salmon",
            "ingredients": [
                "4 salmon fillets",
                "1/4 cup soy sauce",
                "2 tablespoons honey",
                "1 tablespoon ginger, grated",
                "2 cloves garlic, minced",
                "Sesame seeds",
                "Green onions"
            ],
            "instructions": [
                "Mix soy, honey, ginger, garlic.",
                "Marinate salmon 30 minutes.",
                "Bake at 400°F for 12 minutes.",
                "Garnish with seeds and onions.",
                "Serve with rice."
            ]
        },
        {
            "name": "Stir-Fried Vegetables",
            "ingredients": [
                "2 cups broccoli florets",
                "1 bell pepper, sliced",
                "1 carrot, sliced",
                "2 tablespoons soy sauce",
                "1 tablespoon oil",
                "1 clove garlic, minced",
                "Ginger, grated"
            ],
            "instructions": [
                "Heat oil in wok.",
                "Add garlic and ginger, stir.",
                "Add vegetables, stir-fry 5 minutes.",
                "Add soy sauce, cook 2 more minutes.",
                "Serve hot."
            ]
        },
        {
            "name": "Teriyaki Chicken",
            "ingredients": [
                "1 pound chicken thighs",
                "1/4 cup soy sauce",
                "2 tablespoons sugar",
                "1 tablespoon mirin",
                "1 teaspoon ginger",
                "Sesame seeds"
            ],
            "instructions": [
                "Mix soy, sugar, mirin, ginger.",
                "Marinate chicken 1 hour.",
                "Grill or bake until cooked.",
                "Garnish with seeds.",
                "Serve with rice."
            ]
        },
        {
            "name": "Beef Stir-Fry",
            "ingredients": [
                "1 pound beef strips",
                "2 tablespoons soy sauce",
                "1 tablespoon cornstarch",
                "1 onion, sliced",
                "1 bell pepper, sliced",
                "Oil for frying"
            ],
            "instructions": [
                "Marinate beef in soy and cornstarch.",
                "Heat oil, stir-fry beef.",
                "Add vegetables, cook until tender.",
                "Serve over noodles."
            ]
        },
        {
            "name": "Soy Dipping Sauce",
            "ingredients": [
                "1/4 cup soy sauce",
                "1 tablespoon rice vinegar",
                "1 teaspoon sesame oil",
                "1 clove garlic, minced",
                "Green onions, chopped"
            ],
            "instructions": [
                "Mix all ingredients.",
                "Let sit 10 minutes.",
                "Use for dumplings or sushi.",
                "Store in fridge."
            ]
        }
    ],
    "vinegar": [
        {
            "name": "Vinegar Coleslaw",
            "ingredients": [
                "4 cups cabbage, shredded",
                "1/4 cup vinegar",
                "2 tablespoons sugar",
                "1/4 cup oil",
                "Salt and pepper",
                "Carrot, shredded"
            ],
            "instructions": [
                "Mix cabbage and carrot.",
                "Whisk vinegar, sugar, oil, salt, pepper.",
                "Pour over vegetables.",
                "Toss and chill 1 hour.",
                "Serve cold."
            ]
        },
        {
            "name": "Pickled Vegetables",
            "ingredients": [
                "2 cups cucumbers, sliced",
                "1 cup vinegar",
                "1/2 cup water",
                "1/4 cup sugar",
                "1 teaspoon salt",
                "Dill, garlic"
            ],
            "instructions": [
                "Boil vinegar, water, sugar, salt.",
                "Pour over cucumbers in jar.",
                "Add dill and garlic.",
                "Refrigerate 24 hours.",
                "Enjoy pickled."
            ]
        },
        {
            "name": "Balsamic Glazed Carrots",
            "ingredients": [
                "1 pound carrots, sliced",
                "2 tablespoons balsamic vinegar",
                "1 tablespoon honey",
                "1 tablespoon butter",
                "Salt and pepper"
            ],
            "instructions": [
                "Cook carrots in boiling water 5 minutes.",
                "Drain, add butter, honey, vinegar.",
                "Cook until glazed.",
                "Season with salt and pepper.",
                "Serve warm."
            ]
        },
        {
            "name": "Vinegar Marinade for Steak",
            "ingredients": [
                "1/4 cup vinegar",
                "2 tablespoons oil",
                "2 cloves garlic, minced",
                "1 teaspoon rosemary",
                "Salt and pepper",
                "Steak cuts"
            ],
            "instructions": [
                "Mix vinegar, oil, garlic, rosemary, salt, pepper.",
                "Marinate steak 2 hours.",
                "Grill to desired doneness.",
                "Rest before slicing.",
                "Serve with sides."
            ]
        },
        {
            "name": "Fruit Vinegar Salad",
            "ingredients": [
                "Mixed greens",
                "Strawberries, sliced",
                "1/4 cup vinegar",
                "2 tablespoons honey",
                "1/4 cup oil",
                "Feta cheese"
            ],
            "instructions": [
                "Arrange greens and strawberries.",
                "Whisk vinegar, honey, oil.",
                "Drizzle over salad.",
                "Top with feta.",
                "Toss and serve."
            ]
        }
    ],
    "hot sauce": [
        {
            "name": "Spicy Buffalo Wings",
            "ingredients": [
                "2 pounds wings",
                "1/2 cup hot sauce",
                "1/4 cup butter",
                "1 teaspoon garlic powder",
                "Blue cheese dressing",
                "Celery sticks"
            ],
            "instructions": [
                "Bake wings at 425°F for 45 minutes.",
                "Mix hot sauce, butter, garlic.",
                "Toss wings in sauce.",
                "Serve with dressing and celery."
            ]
        },
        {
            "name": "Hot Sauce Deviled Eggs",
            "ingredients": [
                "6 eggs, hard-boiled",
                "2 tablespoons hot sauce",
                "1/4 cup mayonnaise",
                "1 teaspoon mustard",
                "Paprika"
            ],
            "instructions": [
                "Halve eggs, remove yolks.",
                "Mix yolks with mayo, mustard, hot sauce.",
                "Fill egg whites.",
                "Sprinkle paprika.",
                "Chill and serve."
            ]
        },
        {
            "name": "Spicy Quesadillas",
            "ingredients": [
                "Tortillas",
                "Cheese, shredded",
                "Chicken, cooked",
                "Hot sauce",
                "Sour cream"
            ],
            "instructions": [
                "Layer cheese, chicken, hot sauce on tortilla.",
                "Top with another tortilla.",
                "Cook in skillet until cheese melts.",
                "Cut into wedges.",
                "Serve with sour cream."
            ]
        },
        {
            "name": "Hot Sauce Pizza",
            "ingredients": [
                "Pizza dough",
                "Tomato sauce mixed with hot sauce",
                "Cheese",
                "Pepperoni",
                "Jalapeños"
            ],
            "instructions": [
                "Roll out dough.",
                "Spread sauce.",
                "Add toppings.",
                "Bake at 450°F for 15 minutes.",
                "Cool slightly before cutting."
            ]
        },
        {
            "name": "Spicy Shrimp Cocktail",
            "ingredients": [
                "1 pound shrimp, cooked",
                "1/2 cup ketchup",
                "2 tablespoons hot sauce",
                "1 tablespoon horseradish",
                "Lemon juice"
            ],
            "instructions": [
                "Mix ketchup, hot sauce, horseradish, lemon.",
                "Chill shrimp.",
                "Serve with sauce.",
                "Great appetizer."
            ]
        }
    ],
    "barbecue sauce": [
        {
            "name": "BBQ Pulled Pork",
            "ingredients": [
                "2 pounds pork shoulder",
                "1 cup barbecue sauce",
                "1 onion, chopped",
                "2 cloves garlic",
                "Salt and pepper",
                "Buns"
            ],
            "instructions": [
                "Slow cook pork with onion, garlic, salt, pepper.",
                "Shred after 8 hours.",
                "Mix with BBQ sauce.",
                "Serve on buns."
            ]
        },
        {
            "name": "BBQ Chicken Skewers",
            "ingredients": [
                "1 pound chicken, cubed",
                "1/2 cup barbecue sauce",
                "1 bell pepper, cubed",
                "Onion, cubed",
                "Skewers"
            ],
            "instructions": [
                "Marinate chicken in BBQ sauce.",
                "Thread on skewers with veggies.",
                "Grill 10 minutes, turning.",
                "Brush with more sauce.",
                "Serve hot."
            ]
        },
        {
            "name": "BBQ Baked Beans",
            "ingredients": [
                "2 cans beans",
                "1/2 cup barbecue sauce",
                "1/4 cup brown sugar",
                "1 onion, chopped",
                "Bacon"
            ],
            "instructions": [
                "Mix all ingredients.",
                "Bake at 350°F for 30 minutes.",
                "Stir occasionally.",
                "Serve warm."
            ]
        },
        {
            "name": "BBQ Ribs",
            "ingredients": [
                "Rack of ribs",
                "1 cup barbecue sauce",
                "1 tablespoon paprika",
                "Salt and pepper",
                "Garlic powder"
            ],
            "instructions": [
                "Rub ribs with spices.",
                "Slow cook 2 hours.",
                "Brush with BBQ sauce.",
                "Broil 5 minutes.",
                "Slice and serve."
            ]
        },
        {
            "name": "BBQ Sliders",
            "ingredients": [
                "Ground beef",
                "BBQ sauce",
                "Slider buns",
                "Cheese slices",
                "Onion rings"
            ],
            "instructions": [
                "Form mini patties.",
                "Cook with BBQ sauce.",
                "Add cheese.",
                "Assemble on buns.",
                "Serve with onions."
            ]
        }
    ],
    "honey": [
        {
            "name": "Honey Glazed Ham",
            "ingredients": [
                "Ham",
                "1/2 cup honey",
                "1/4 cup mustard",
                "Cloves",
                "Pineapple slices"
            ],
            "instructions": [
                "Score ham.",
                "Mix honey and mustard.",
                "Brush on ham.",
                "Bake with pineapple.",
                "Serve sliced."
            ]
        },
        {
            "name": "Honey Mustard Dressing",
            "ingredients": [
                "1/4 cup honey",
                "1/4 cup mustard",
                "1/4 cup oil",
                "Vinegar",
                "Salt"
            ],
            "instructions": [
                "Whisk all together.",
                "Chill.",
                "Use on salads."
            ]
        },
        {
            "name": "Honey Baked Chicken",
            "ingredients": [
                "Chicken pieces",
                "1/4 cup honey",
                "Soy sauce",
                "Garlic",
                "Ginger"
            ],
            "instructions": [
                "Marinate chicken.",
                "Bake at 375°F.",
                "Baste with marinade.",
                "Serve with rice."
            ]
        },
        {
            "name": "Honey Yogurt Parfait",
            "ingredients": [
                "Yogurt",
                "Honey",
                "Granola",
                "Berries"
            ],
            "instructions": [
                "Layer yogurt, honey, granola, berries.",
                "Repeat.",
                "Serve cold."
            ]
        },
        {
            "name": "Honey Lemon Tea",
            "ingredients": [
                "Tea bags",
                "Lemon slices",
                "Honey",
                "Hot water"
            ],
            "instructions": [
                "Brew tea.",
                "Add honey and lemon.",
                "Stir.",
                "Enjoy warm."
            ]
        }
    ],
    "olive oil": [
        {
            "name": "Olive Oil Bread Dip",
            "ingredients": [
                "1/2 cup olive oil",
                "Balsamic vinegar",
                "Garlic",
                "Herbs",
                "Bread"
            ],
            "instructions": [
                "Mix oil, vinegar, garlic, herbs.",
                "Dip bread.",
                "Enjoy."
            ]
        },
        {
            "name": "Roasted Vegetables",
            "ingredients": [
                "Mixed veggies",
                "Olive oil",
                "Salt",
                "Pepper",
                "Herbs"
            ],
            "instructions": [
                "Toss veggies with oil, salt, pepper.",
                "Roast at 425°F.",
                "Stir halfway.",
                "Serve hot."
            ]
        },
        {
            "name": "Olive Oil Pasta",
            "ingredients": [
                "Pasta",
                "Olive oil",
                "Garlic",
                "Parmesan",
                "Red pepper flakes"
            ],
            "instructions": [
                "Cook pasta.",
                "Sauté garlic in oil.",
                "Toss with pasta.",
                "Add cheese and flakes."
            ]
        },
        {
            "name": "Olive Oil Salad Dressing",
            "ingredients": [
                "Olive oil",
                "Vinegar",
                "Mustard",
                "Honey",
                "Salt"
            ],
            "instructions": [
                "Whisk together.",
                "Pour over salad.",
                "Toss."
            ]
        },
        {
            "name": "Garlic Olive Oil Bread",
            "ingredients": [
                "Bread slices",
                "Olive oil",
                "Garlic",
                "Parsley"
            ],
            "instructions": [
                "Brush bread with oil.",
                "Rub with garlic.",
                "Sprinkle parsley.",
                "Toast."
            ]
        }
    ],
    "balsamic vinegar": [
        {
            "name": "Balsamic Reduction",
            "ingredients": [
                "1 cup balsamic vinegar",
                "Sugar optional"
            ],
            "instructions": [
                "Simmer vinegar until reduced.",
                "Add sugar if desired.",
                "Use as glaze."
            ]
        },
        {
            "name": "Balsamic Strawberries",
            "ingredients": [
                "Strawberries",
                "Balsamic vinegar",
                "Sugar",
                "Mint"
            ],
            "instructions": [
                "Slice strawberries.",
                "Toss with vinegar and sugar.",
                "Chill.",
                "Garnish with mint."
            ]
        },
        {
            "name": "Balsamic Vinaigrette",
            "ingredients": [
                "Balsamic vinegar",
                "Olive oil",
                "Mustard",
                "Honey",
                "Salt"
            ],
            "instructions": [
                "Whisk all.",
                "Dress salad."
            ]
        },
        {
            "name": "Balsamic Glazed Pork",
            "ingredients": [
                "Pork tenderloin",
                "Balsamic vinegar",
                "Honey",
                "Garlic"
            ],
            "instructions": [
                "Marinate pork.",
                "Roast.",
                "Glaze with reduction."
            ]
        },
        {
            "name": "Caprese Salad",
            "ingredients": [
                "Tomatoes",
                "Mozzarella",
                "Basil",
                "Balsamic vinegar",
                "Olive oil"
            ],
            "instructions": [
                "Layer ingredients.",
                "Drizzle with oil and vinegar.",
                "Serve."
            ]
        }
    ],
    "sriracha": [
        {
            "name": "Sriracha Shrimp",
            "ingredients": [
                "1 pound shrimp",
                "2 tablespoons sriracha",
                "1 tablespoon honey",
                "1 tablespoon soy sauce",
                "2 cloves garlic, minced",
                "1 tablespoon oil",
                "Lime wedges",
                "Cilantro"
            ],
            "instructions": [
                "Mix sriracha, honey, soy, garlic.",
                "Marinate shrimp 15 minutes.",
                "Heat oil, cook shrimp 2-3 minutes per side.",
                "Serve with lime and cilantro.",
                "Great with rice."
            ]
        },
        {
            "name": "Sriracha Mayo",
            "ingredients": [
                "1/2 cup mayonnaise",
                "2 tablespoons sriracha",
                "1 teaspoon lime juice",
                "Salt"
            ],
            "instructions": [
                "Mix mayo, sriracha, lime, salt.",
                "Chill 30 minutes.",
                "Use as dip or spread.",
                "Perfect for burgers."
            ]
        },
        {
            "name": "Sriracha Chicken Wings",
            "ingredients": [
                "2 pounds wings",
                "1/4 cup sriracha",
                "2 tablespoons butter",
                "1 tablespoon honey",
                "Garlic powder",
                "Salt"
            ],
            "instructions": [
                "Bake wings at 400°F for 40 minutes.",
                "Mix sriracha, butter, honey, garlic.",
                "Toss wings in sauce.",
                "Broil 5 minutes.",
                "Serve hot."
            ]
        },
        {
            "name": "Sriracha Fried Rice",
            "ingredients": [
                "2 cups cooked rice",
                "2 tablespoons sriracha",
                "1 egg",
                "1 cup mixed veggies",
                "Soy sauce",
                "Green onions"
            ],
            "instructions": [
                "Scramble egg in pan.",
                "Add veggies, cook.",
                "Add rice, soy, sriracha.",
                "Stir-fry 5 minutes.",
                "Garnish with onions."
            ]
        },
        {
            "name": "Sriracha Pizza",
            "ingredients": [
                "Pizza dough",
                "Tomato sauce",
                "Mozzarella",
                "Sriracha drizzled",
                "Pepperoni",
                "Jalapeños"
            ],
            "instructions": [
                "Roll dough.",
                "Spread sauce, add cheese, toppings.",
                "Drizzle sriracha.",
                "Bake at 475°F for 12 minutes.",
                "Slice and enjoy."
            ]
        }
    ],
    "worcestershire sauce": [
        {
            "name": "Worcestershire Steak",
            "ingredients": [
                "Steak",
                "2 tablespoons Worcestershire",
                "Garlic",
                "Oil",
                "Salt and pepper"
            ],
            "instructions": [
                "Marinate steak in Worcestershire, garlic, oil.",
                "Grill to medium.",
                "Rest 5 minutes.",
                "Slice and serve."
            ]
        },
        {
            "name": "Bloody Mary",
            "ingredients": [
                "Vodka",
                "Tomato juice",
                "Worcestershire",
                "Hot sauce",
                "Lemon",
                "Celery salt"
            ],
            "instructions": [
                "Mix vodka, juice, Worcestershire, sauce, lemon.",
                "Rim glass with salt.",
                "Pour over ice.",
                "Garnish with celery."
            ]
        },
        {
            "name": "Worcestershire Burgers",
            "ingredients": [
                "Ground beef",
                "1 tablespoon Worcestershire",
                "Onion powder",
                "Buns",
                "Cheese"
            ],
            "instructions": [
                "Mix beef, Worcestershire, onion powder.",
                "Form patties.",
                "Grill 5 minutes per side.",
                "Add cheese.",
                "Serve on buns."
            ]
        },
        {
            "name": "Caesar Salad Dressing",
            "ingredients": [
                "Anchovies",
                "Garlic",
                "Worcestershire",
                "Lemon",
                "Oil",
                "Parmesan"
            ],
            "instructions": [
                "Blend anchovies, garlic, Worcestershire, lemon.",
                "Slowly add oil.",
                "Stir in parmesan.",
                "Toss with romaine."
            ]
        },
        {
            "name": "Worcestershire Meatballs",
            "ingredients": [
                "Ground beef",
                "Breadcrumbs",
                "Egg",
                "Worcestershire",
                "Onion",
                "Garlic"
            ],
            "instructions": [
                "Mix all ingredients.",
                "Form balls.",
                "Bake at 375°F for 20 minutes.",
                "Serve with sauce."
            ]
        }
    ],
    "maple syrup": [
        {
            "name": "Maple Glazed Bacon",
            "ingredients": [
                "1 pound bacon",
                "1/4 cup maple syrup",
                "Black pepper"
            ],
            "instructions": [
                "Preheat oven to 400°F.",
                "Lay bacon on baking sheet.",
                "Brush with maple syrup.",
                "Sprinkle pepper.",
                "Bake 15-20 minutes.",
                "Serve crispy."
            ]
        },
        {
            "name": "Maple Pecan Pie",
            "ingredients": [
                "Pie crust",
                "1 cup maple syrup",
                "3 eggs",
                "1 cup pecans",
                "Butter"
            ],
            "instructions": [
                "Preheat oven to 350°F.",
                "Mix syrup, eggs, pecans.",
                "Pour into crust.",
                "Bake 50 minutes.",
                "Cool before serving."
            ]
        },
        {
            "name": "Maple Salmon",
            "ingredients": [
                "Salmon fillets",
                "1/4 cup maple syrup",
                "Soy sauce",
                "Garlic",
                "Ginger"
            ],
            "instructions": [
                "Mix syrup, soy, garlic, ginger.",
                "Marinate salmon.",
                "Bake at 400°F for 15 minutes.",
                "Serve with veggies."
            ]
        },
        {
            "name": "Maple Oatmeal",
            "ingredients": [
                "Oats",
                "Maple syrup",
                "Milk",
                "Bananas",
                "Nuts"
            ],
            "instructions": [
                "Cook oats with milk.",
                "Stir in syrup.",
                "Top with bananas and nuts.",
                "Enjoy warm."
            ]
        },
        {
            "name": "Maple Carrots",
            "ingredients": [
                "Carrots, sliced",
                "Maple syrup",
                "Butter",
                "Salt"
            ],
            "instructions": [
                "Boil carrots until tender.",
                "Drain, add butter and syrup.",
                "Cook until glazed.",
                "Season with salt."
            ]
        }
    ],
    "peanut butter": [
        {
            "name": "Peanut Butter Cookies",
            "ingredients": [
                "1 cup peanut butter",
                "1/2 cup sugar",
                "1 egg",
                "Flour",
                "Baking soda"
            ],
            "instructions": [
                "Preheat oven to 350°F.",
                "Mix all ingredients.",
                "Form balls, flatten.",
                "Bake 10 minutes.",
                "Cool on wire rack."
            ]
        },
        {
            "name": "Peanut Butter Sandwich",
            "ingredients": [
                "Bread",
                "Peanut butter",
                "Jelly",
                "Banana optional"
            ],
            "instructions": [
                "Spread peanut butter on bread.",
                "Add jelly and banana.",
                "Top with another slice.",
                "Cut and enjoy."
            ]
        },
        {
            "name": "Peanut Sauce",
            "ingredients": [
                "Peanut butter",
                "Soy sauce",
                "Lime",
                "Garlic",
                "Water"
            ],
            "instructions": [
                "Mix peanut butter, soy, lime, garlic.",
                "Thin with water.",
                "Use as dip or sauce."
            ]
        },
        {
            "name": "Peanut Butter Balls",
            "ingredients": [
                "Peanut butter",
                "Butter",
                "Powdered sugar",
                "Chocolate chips"
            ],
            "instructions": [
                "Mix peanut butter, butter, sugar.",
                "Form balls.",
                "Dip in melted chocolate.",
                "Chill until set."
            ]
        },
        {
            "name": "Peanut Butter Chicken",
            "ingredients": [
                "Chicken",
                "Peanut butter",
                "Soy sauce",
                "Honey",
                "Garlic"
            ],
            "instructions": [
                "Mix peanut butter, soy, honey, garlic.",
                "Marinate chicken.",
                "Bake or stir-fry.",
                "Serve with rice."
            ]
        }
    ],
    "chocolate syrup": [
        {
            "name": "Chocolate Milk",
            "ingredients": [
                "Milk",
                "Chocolate syrup",
                "Ice optional"
            ],
            "instructions": [
                "Pour milk into glass.",
                "Add syrup.",
                "Stir well.",
                "Add ice if desired."
            ]
        },
        {
            "name": "Chocolate Sundae",
            "ingredients": [
                "Ice cream",
                "Chocolate syrup",
                "Whipped cream",
                "Cherries"
            ],
            "instructions": [
                "Scoop ice cream.",
                "Drizzle with syrup.",
                "Top with cream and cherry.",
                "Serve immediately."
            ]
        },
        {
            "name": "Chocolate Cake",
            "ingredients": [
                "Cake mix",
                "Chocolate syrup",
                "Eggs",
                "Oil",
                "Water"
            ],
            "instructions": [
                "Mix ingredients.",
                "Bake at 350°F for 30 minutes.",
                "Cool and frost.",
                "Enjoy."
            ]
        },
        {
            "name": "Chocolate Pancakes",
            "ingredients": [
                "Pancake mix",
                "Chocolate syrup",
                "Milk",
                "Eggs"
            ],
            "instructions": [
                "Mix batter with syrup.",
                "Cook on griddle.",
                "Flip when bubbles form.",
                "Serve with more syrup."
            ]
        },
        {
            "name": "Chocolate Banana Smoothie",
            "ingredients": [
                "Bananas",
                "Chocolate syrup",
                "Milk",
                "Yogurt"
            ],
            "instructions": [
                "Blend all ingredients.",
                "Pour into glass.",
                "Serve cold."
            ]
        }
    ],
    "relish": [
        {
            "name": "Hot Dog with Relish",
            "ingredients": [
                "Hot dog",
                "Bun",
                "Relish",
                "Mustard",
                "Onions"
            ],
            "instructions": [
                "Grill hot dog.",
                "Place in bun.",
                "Top with relish, mustard, onions.",
                "Serve."
            ]
        },
        {
            "name": "Relish Tray",
            "ingredients": [
                "Relish",
                "Crackers",
                "Cheese",
                "Olives"
            ],
            "instructions": [
                "Arrange on platter.",
                "Serve with crackers.",
                "Enjoy as appetizer."
            ]
        },
        {
            "name": "Tuna Salad with Relish",
            "ingredients": [
                "Tuna",
                "Mayo",
                "Relish",
                "Celery",
                "Onion"
            ],
            "instructions": [
                "Mix all ingredients.",
                "Chill.",
                "Serve on bread."
            ]
        },
        {
            "name": "Relish Dip",
            "ingredients": [
                "Cream cheese",
                "Relish",
                "Sour cream",
                "Garlic powder"
            ],
            "instructions": [
                "Mix cream cheese, relish, sour cream.",
                "Add garlic powder.",
                "Chill and serve."
            ]
        },
        {
            "name": "Hamburger with Relish",
            "ingredients": [
                "Ground beef",
                "Bun",
                "Relish",
                "Lettuce",
                "Tomato"
            ],
            "instructions": [
                "Form patty.",
                "Grill.",
                "Assemble with toppings.",
                "Serve."
            ]
        }
    ],
    "pickle juice": [
        {
            "name": "Pickle Juice Chicken",
            "ingredients": [
                "Chicken",
                "Pickle juice",
                "Flour",
                "Spices"
            ],
            "instructions": [
                "Marinate chicken in juice.",
                "Coat with flour.",
                "Fry until golden.",
                "Serve."
            ]
        },
        {
            "name": "Pickle Juice Brine",
            "ingredients": [
                "Pickle juice",
                "Water",
                "Salt",
                "Sugar"
            ],
            "instructions": [
                "Mix for brine.",
                "Use for pickling.",
                "Store in fridge."
            ]
        },
        {
            "name": "Pickle Juice Martini",
            "ingredients": [
                "Vodka",
                "Pickle juice",
                "Olives"
            ],
            "instructions": [
                "Shake vodka and juice.",
                "Strain into glass.",
                "Garnish with olive."
            ]
        },
        {
            "name": "Pickle Juice Salad Dressing",
            "ingredients": [
                "Pickle juice",
                "Oil",
                "Mustard",
                "Honey"
            ],
            "instructions": [
                "Whisk together.",
                "Dress salad.",
                "Toss."
            ]
        },
        {
            "name": "Pickle Juice Pork",
            "ingredients": [
                "Pork",
                "Pickle juice",
                "Garlic",
                "Herbs"
            ],
            "instructions": [
                "Marinate pork.",
                "Roast.",
                "Serve sliced."
            ]
        }
    ]
}

def get_condiment():
    """Get condiment input from user."""
    return input("Enter condiment(s) separated by commas (e.g., mustard, ketchup): ").strip().lower()

def find_recipes(condiments):
    """Find recipes for the given list of condiments."""
    combined_recipes = []
    unknown_condiments = []
    for condiment in condiments:
        condiment = condiment.strip()
        if condiment in recipes:
            combined_recipes.extend(recipes[condiment])
        else:
            unknown_condiments.append(condiment)
    return combined_recipes, unknown_condiments

def display_recipes(recipes_list):
    """Display the recipes."""
    if not recipes_list:
        print("No recipes found for the given condiments. Try another one.")
        return
    for recipe in recipes_list:
        print(f"\nRecipe: {recipe['name']}")
        print("Ingredients:")
        for ing in recipe['ingredients']:
            print(f"- {ing}")
        print("Instructions:")
        for i, step in enumerate(recipe['instructions'], 1):
            print(f"{i}. {step}")
        print("-" * 50)

def main():
    """Main function to run the program."""
    print("Welcome to the Condiment Recipe Suggester!")
    print("Type 'exit' or 'quit' to stop.")
    try:
        while True:
            user_input = input("Enter condiment(s) separated by commas (e.g., mustard, ketchup): ").strip().lower()
            if not user_input:
                print("Please enter at least one condiment.")
                continue
            if user_input in ['exit', 'quit']:
                print("Goodbye!")
                break
            condiments = [c.strip() for c in user_input.split(',')]
            recs, unknowns = find_recipes(condiments)
            display_recipes(recs)
            if unknowns:
                print("\nNo recipes found for these condiments: " + ", ".join(unknowns))
                print("Try different condiments or check spelling.")
    except KeyboardInterrupt:
        print("\nGoodbye!")

if __name__ == "__main__":
    main()

# Additional recipes added for more condiments and meats
recipes.update({
    "tahini": [
        {
            "name": "Tahini Dressing",
            "ingredients": [
                "1/4 cup tahini",
                "2 tablespoons lemon juice",
                "1 clove garlic, minced",
                "2 tablespoons water",
                "Salt to taste"
            ],
            "instructions": [
                "Whisk all ingredients until smooth.",
                "Add more water if needed.",
                "Use as salad dressing or dip."
            ]
        }
    ],
    "pesto": [
        {
            "name": "Classic Pesto Pasta",
            "ingredients": [
                "2 cups fresh basil leaves",
                "1/2 cup pine nuts",
                "1/2 cup grated Parmesan",
                "2 cloves garlic",
                "1/2 cup olive oil",
                "Salt and pepper"
            ],
            "instructions": [
                "Blend basil, pine nuts, Parmesan, garlic.",
                "Slowly add olive oil while blending.",
                "Season with salt and pepper.",
                "Toss with cooked pasta."
            ]
        }
    ],
    "chipotle sauce": [
        {
            "name": "Chipotle Mayo",
            "ingredients": [
                "1/2 cup mayonnaise",
                "2 tablespoons chipotle peppers in adobo",
                "1 tablespoon lime juice",
                "Salt to taste"
            ],
            "instructions": [
                "Blend all ingredients until smooth.",
                "Use as sandwich spread or dip."
            ]
        }
    ],
    "ranch dressing": [
        {
            "name": "Ranch Chicken Salad",
            "ingredients": [
                "2 cups cooked chicken, shredded",
                "1/2 cup ranch dressing",
                "1 celery stalk, chopped",
                "1/4 cup grapes, halved",
                "1/4 cup almonds, chopped",
                "Salt and pepper"
            ],
            "instructions": [
                "Mix chicken, ranch, celery, grapes, almonds.",
                "Season with salt and pepper.",
                "Chill for 30 minutes.",
                "Serve on lettuce leaves."
            ]
        },
        {
            "name": "Ranch Potato Salad",
            "ingredients": [
                "4 potatoes, boiled and cubed",
                "1/2 cup ranch dressing",
                "2 tablespoons mustard",
                "1/4 cup celery, chopped",
                "1/4 cup onion, chopped",
                "2 hard-boiled eggs, chopped"
            ],
            "instructions": [
                "Mix potatoes, ranch, mustard, celery, onion, eggs.",
                "Chill overnight.",
                "Stir before serving.",
                "Perfect picnic food."
            ]
        },
        {
            "name": "Ranch Dip",
            "ingredients": [
                "1 cup sour cream",
                "1/2 cup ranch dressing",
                "1 teaspoon garlic powder",
                "1 teaspoon onion powder",
                "1 teaspoon dill weed"
            ],
            "instructions": [
                "Mix all ingredients.",
                "Chill for 1 hour.",
                "Serve with veggies or chips.",
                "Great for parties."
            ]
        },
        {
            "name": "Ranch Pizza",
            "ingredients": [
                "Pizza dough",
                "1/2 cup ranch dressing",
                "2 cups mozzarella cheese",
                "1 cup cooked chicken",
                "1/2 cup bacon, crumbled"
            ],
            "instructions": [
                "Roll out dough.",
                "Spread ranch on dough.",
                "Add cheese, chicken, bacon.",
                "Bake at 425°F for 15 minutes.",
                "Slice and serve."
            ]
        },
        {
            "name": "Ranch Coleslaw",
            "ingredients": [
                "4 cups cabbage, shredded",
                "1 carrot, shredded",
                "1/2 cup ranch dressing",
                "2 tablespoons vinegar",
                "1 tablespoon sugar"
            ],
            "instructions": [
                "Mix cabbage and carrot.",
                "Whisk ranch, vinegar, sugar.",
                "Toss with vegetables.",
                "Chill 1 hour.",
                "Serve with barbecue."
            ]
        }
    ],
    "blue cheese dressing": [
        {
            "name": "Blue Cheese Buffalo Wings",
            "ingredients": [
                "2 pounds chicken wings",
                "1/2 cup hot sauce",
                "1/4 cup butter",
                "1/2 cup blue cheese dressing",
                "Celery sticks"
            ],
            "instructions": [
                "Bake wings at 425°F for 45 minutes.",
                "Mix hot sauce and butter.",
                "Toss wings in sauce.",
                "Serve with blue cheese dressing and celery."
            ]
        },
        {
            "name": "Blue Cheese Salad",
            "ingredients": [
                "Mixed greens",
                "1/2 cup blue cheese dressing",
                "1/4 cup blue cheese crumbles",
                "1/4 cup walnuts",
                "1 pear, sliced"
            ],
            "instructions": [
                "Arrange greens on plate.",
                "Drizzle with dressing.",
                "Top with cheese, walnuts, pear.",
                "Toss lightly.",
                "Serve immediately."
            ]
        },
        {
            "name": "Blue Cheese Burgers",
            "ingredients": [
                "1 pound ground beef",
                "1/4 cup blue cheese dressing",
                "1/4 cup blue cheese crumbles",
                "Buns",
                "Lettuce, tomato"
            ],
            "instructions": [
                "Mix beef with dressing and crumbles.",
                "Form patties.",
                "Grill 4-5 minutes per side.",
                "Assemble on buns with toppings.",
                "Serve hot."
            ]
        },
        {
            "name": "Blue Cheese Dip",
            "ingredients": [
                "1 cup sour cream",
                "1/2 cup blue cheese dressing",
                "1/4 cup blue cheese crumbles",
                "1 teaspoon garlic powder",
                "Chives"
            ],
            "instructions": [
                "Mix sour cream, dressing, crumbles, garlic.",
                "Chill 1 hour.",
                "Garnish with chives.",
                "Serve with wings or veggies."
            ]
        },
        {
            "name": "Blue Cheese Steak Salad",
            "ingredients": [
                "Steak, grilled and sliced",
                "Mixed greens",
                "1/2 cup blue cheese dressing",
                "1/4 cup blue cheese crumbles",
                "Cherry tomatoes"
            ],
            "instructions": [
                "Arrange greens, steak, tomatoes.",
                "Drizzle with dressing.",
                "Top with crumbles.",
                "Toss and serve.",
                "Enjoy as main dish."
            ]
        }
    ],
    "thousand island dressing": [
        {
            "name": "Thousand Island Salad",
            "ingredients": [
                "Mixed greens",
                "1/2 cup thousand island dressing",
                "1/4 cup cherry tomatoes",
                "1/4 cup cucumber, sliced",
                "1/4 cup red onion, sliced",
                "Hard-boiled eggs"
            ],
            "instructions": [
                "Arrange greens on plate.",
                "Add tomatoes, cucumber, onion, eggs.",
                "Drizzle with dressing.",
                "Toss and serve.",
                "Classic salad."
            ]
        },
        {
            "name": "Thousand Island Dip",
            "ingredients": [
                "1 cup sour cream",
                "1/2 cup thousand island dressing",
                "1 teaspoon paprika",
                "1 teaspoon onion powder",
                "Chives"
            ],
            "instructions": [
                "Mix sour cream and dressing.",
                "Add paprika and onion powder.",
                "Chill 1 hour.",
                "Garnish with chives.",
                "Serve with chips."
            ]
        },
        {
            "name": "Thousand Island Burgers",
            "ingredients": [
                "1 pound ground beef",
                "1/4 cup thousand island dressing",
                "Buns",
                "Lettuce, tomato, onion",
                "Cheese slices"
            ],
            "instructions": [
                "Mix beef with dressing.",
                "Form patties.",
                "Grill 4-5 minutes per side.",
                "Add cheese.",
                "Assemble on buns with toppings."
            ]
        },
        {
            "name": "Thousand Island Chicken",
            "ingredients": [
                "4 chicken breasts",
                "1/2 cup thousand island dressing",
                "1 tablespoon mustard",
                "1 teaspoon garlic powder",
                "Salt and pepper"
            ],
            "instructions": [
                "Mix dressing, mustard, garlic, salt, pepper.",
                "Marinate chicken 30 minutes.",
                "Bake at 375°F for 25 minutes.",
                "Serve with sides."
            ]
        },
        {
            "name": "Thousand Island Coleslaw",
            "ingredients": [
                "4 cups cabbage, shredded",
                "1 carrot, shredded",
                "1/2 cup thousand island dressing",
                "2 tablespoons vinegar",
                "1 tablespoon sugar"
            ],
            "instructions": [
                "Mix cabbage and carrot.",
                "Whisk dressing, vinegar, sugar.",
                "Toss with vegetables.",
                "Chill 1 hour.",
                "Serve cold."
            ]
        }
    ],
    "italian dressing": [
        {
            "name": "Italian Salad",
            "ingredients": [
                "Mixed greens",
                "1/2 cup italian dressing",
                "Cherry tomatoes",
                "Cucumber, sliced",
                "Red onion, sliced",
                "Parmesan cheese"
            ],
            "instructions": [
                "Arrange greens on plate.",
                "Add tomatoes, cucumber, onion.",
                "Drizzle with dressing.",
                "Top with parmesan.",
                "Toss and serve."
            ]
        },
        {
            "name": "Italian Pasta Salad",
            "ingredients": [
                "2 cups cooked pasta",
                "1/2 cup italian dressing",
                "1/4 cup olives",
                "1/4 cup pepperoni",
                "1/4 cup mozzarella, cubed",
                "Basil"
            ],
            "instructions": [
                "Mix pasta with dressing.",
                "Add olives, pepperoni, mozzarella.",
                "Toss and chill.",
                "Garnish with basil.",
                "Serve cold."
            ]
        },
        {
            "name": "Italian Chicken",
            "ingredients": [
                "4 chicken breasts",
                "1/2 cup italian dressing",
                "1 teaspoon oregano",
                "1 teaspoon basil",
                "Salt and pepper"
            ],
            "instructions": [
                "Marinate chicken in dressing, oregano, basil.",
                "Grill or bake until cooked.",
                "Slice and serve.",
                "Great with pasta."
            ]
        },
        {
            "name": "Italian Dressing Dip",
            "ingredients": [
                "1 cup cream cheese",
                "1/2 cup italian dressing",
                "1 teaspoon garlic powder",
                "1 teaspoon parsley",
                "Breadsticks"
            ],
            "instructions": [
                "Mix cream cheese and dressing.",
                "Add garlic and parsley.",
                "Chill 1 hour.",
                "Serve with breadsticks."
            ]
        },
        {
            "name": "Italian Marinated Vegetables",
            "ingredients": [
                "Mixed vegetables (zucchini, bell peppers, mushrooms)",
                "1/2 cup italian dressing",
                "1 teaspoon rosemary",
                "1 teaspoon thyme",
                "Salt and pepper"
            ],
            "instructions": [
                "Toss vegetables with dressing, herbs, salt, pepper.",
                "Marinate 30 minutes.",
                "Grill or roast.",
                "Serve hot."
            ]
        }
    ],
    "french dressing": [
        {
            "name": "French Salad",
            "ingredients": [
                "Mixed greens",
                "1/2 cup french dressing",
                "1/4 cup croutons",
                "1/4 cup parmesan",
                "Cherry tomatoes",
                "Cucumber"
            ],
            "instructions": [
                "Arrange greens.",
                "Add tomatoes, cucumber, croutons.",
                "Drizzle with dressing.",
                "Top with parmesan.",
                "Toss and serve."
            ]
        },
        {
            "name": "French Potato Salad",
            "ingredients": [
                "4 potatoes, boiled and cubed",
                "1/2 cup french dressing",
                "1/4 cup celery, chopped",
                "1/4 cup onion, chopped",
                "2 hard-boiled eggs, chopped",
                "Mustard"
            ],
            "instructions": [
                "Mix potatoes with dressing.",
                "Add celery, onion, eggs.",
                "Stir in mustard.",
                "Chill and serve."
            ]
        },
        {
            "name": "French Dip",
            "ingredients": [
                "1 cup sour cream",
                "1/2 cup french dressing",
                "1 teaspoon chives",
                "1 teaspoon dill",
                "Veggies or chips"
            ],
            "instructions": [
                "Mix sour cream and dressing.",
                "Add chives and dill.",
                "Chill.",
                "Serve as dip."
            ]
        },
        {
            "name": "French Chicken",
            "ingredients": [
                "4 chicken breasts",
                "1/2 cup french dressing",
                "1 tablespoon honey",
                "1 teaspoon mustard",
                "Salt and pepper"
            ],
            "instructions": [
                "Mix dressing, honey, mustard.",
                "Marinate chicken.",
                "Bake at 375°F for 25 minutes.",
                "Serve with salad."
            ]
        },
        {
            "name": "French Coleslaw",
            "ingredients": [
                "4 cups cabbage, shredded",
                "1 carrot, shredded",
                "1/2 cup french dressing",
                "2 tablespoons vinegar",
                "1 tablespoon sugar"
            ],
            "instructions": [
                "Mix cabbage and carrot.",
                "Whisk dressing, vinegar, sugar.",
                "Toss.",
                "Chill 1 hour.",
                "Serve."
            ]
        }
    ],
    "caesar dressing": [
        {
            "name": "Caesar Salad",
            "ingredients": [
                "Romaine lettuce",
                "1/2 cup caesar dressing",
                "1/4 cup parmesan",
                "Croutons",
                "Anchovies optional",
                "Lemon"
            ],
            "instructions": [
                "Chop lettuce.",
                "Toss with dressing.",
                "Add parmesan and croutons.",
                "Squeeze lemon.",
                "Serve."
            ]
        },
        {
            "name": "Caesar Chicken",
            "ingredients": [
                "4 chicken breasts",
                "1/2 cup caesar dressing",
                "1 teaspoon garlic",
                "1 teaspoon parmesan",
                "Salt and pepper"
            ],
            "instructions": [
                "Marinate chicken in dressing, garlic, parmesan.",
                "Grill or bake.",
                "Slice and serve.",
                "With salad."
            ]
        },
        {
            "name": "Caesar Dip",
            "ingredients": [
                "1 cup sour cream",
                "1/2 cup caesar dressing",
                "1 teaspoon garlic powder",
                "Parmesan",
                "Chives"
            ],
            "instructions": [
                "Mix sour cream and dressing.",
                "Add garlic and parmesan.",
                "Chill.",
                "Garnish with chives.",
                "Serve with bread."
            ]
        },
        {
            "name": "Caesar Pizza",
            "ingredients": [
                "Pizza dough",
                "1/2 cup caesar dressing",
                "2 cups mozzarella",
                "Grilled chicken",
                "Parmesan"
            ],
            "instructions": [
                "Roll dough.",
                "Spread dressing.",
                "Add cheese and chicken.",
                "Bake at 425°F.",
                "Top with parmesan."
            ]
        },
        {
            "name": "Caesar Wrap",
            "ingredients": [
                "Tortillas",
                "Grilled chicken",
                "Romaine",
                "Caesar dressing",
                "Parmesan",
                "Croutons"
            ],
            "instructions": [
                "Fill tortillas with chicken, romaine, dressing, parmesan, croutons.",
                "Roll up.",
                "Cut and serve.",
                "Quick lunch."
            ]
        }
    ],
    "vinaigrette": [
        {
            "name": "Vinaigrette Salad",
            "ingredients": [
                "Mixed greens",
                "1/2 cup vinaigrette",
                "Cherry tomatoes",
                "Cucumber",
                "Red onion",
                "Feta"
            ],
            "instructions": [
                "Arrange greens.",
                "Add veggies.",
                "Drizzle vinaigrette.",
                "Top with feta.",
                "Toss and serve."
            ]
        }
    ],
    "chicken": [
        {
            "name": "Grilled Chicken",
            "ingredients": [
                "4 chicken breasts",
                "2 tablespoons olive oil",
                "1 teaspoon garlic powder",
                "1 teaspoon paprika",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Preheat grill to medium-high.",
                "Mix oil, garlic, paprika, salt, pepper.",
                "Brush on chicken.",
                "Grill 6-7 minutes per side.",
                "Rest 5 minutes.",
                "Serve."
            ]
        },
        {
            "name": "Chicken Stir-Fry",
            "ingredients": [
                "1 pound chicken breast, sliced",
                "2 cups mixed vegetables",
                "2 tablespoons soy sauce",
                "1 tablespoon oil",
                "1 clove garlic, minced"
            ],
            "instructions": [
                "Heat oil in wok.",
                "Add garlic, stir.",
                "Add chicken, cook until browned.",
                "Add vegetables, soy sauce.",
                "Stir-fry 5 minutes.",
                "Serve hot."
            ]
        }
    ],
    "beef": [
        {
            "name": "Beef Stir-Fry",
            "ingredients": [
                "1 pound beef strips",
                "2 cups broccoli",
                "1 bell pepper, sliced",
                "2 tablespoons soy sauce",
                "1 tablespoon oil"
            ],
            "instructions": [
                "Heat oil in pan.",
                "Add beef, cook until browned.",
                "Add vegetables, soy sauce.",
                "Stir-fry 5 minutes.",
                "Serve with rice."
            ]
        }
    ],
    "pork": [
        {
            "name": "Pork Chops",
            "ingredients": [
                "4 pork chops",
                "2 tablespoons oil",
                "1 teaspoon thyme",
                "Salt and pepper"
            ],
            "instructions": [
                "Heat oil in pan.",
                "Season chops with thyme, salt, pepper.",
                "Cook 4-5 minutes per side.",
                "Rest 5 minutes.",
                "Serve."
            ]
        }
    ],
    "fish": [
        {
            "name": "Baked Salmon",
            "ingredients": [
                "4 salmon fillets",
                "2 tablespoons olive oil",
                "1 lemon, sliced",
                "Salt and pepper"
            ],
            "instructions": [
                "Preheat oven to 400°F.",
                "Place salmon on baking sheet.",
                "Drizzle with oil, season.",
                "Top with lemon slices.",
                "Bake 12-15 minutes.",
                "Serve."
            ]
        }
    ],
    "turkey": [
        {
            "name": "Turkey Burgers",
            "ingredients": [
                "1 pound ground turkey",
                "1 egg",
                "1/4 cup breadcrumbs",
                "Salt and pepper",
                "Buns"
            ],
            "instructions": [
                "Mix turkey, egg, breadcrumbs, salt, pepper.",
                "Form patties.",
                "Grill 5 minutes per side.",
                "Serve on buns."
            ]
        }
    ]
})
