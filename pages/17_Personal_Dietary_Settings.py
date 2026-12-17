
import streamlit as st
import pandas as pd

from src.settings_manager import (
    load_settings,
    save_settings,
    reset_settings
)


st.set_page_config(
    page_title="Personal Dietary Settings",
    page_icon="⚙️",
    layout="wide"
)


st.title("⚙️ Personal Dietary Settings")

st.caption(
    "Customize your dietary restrictions "
    "and ingredient tolerances."
)


if "settings_version" not in st.session_state:

    st.session_state.settings_version = 0


settings = load_settings()

ingredients = settings["ingredients"]

limits = settings["limits"]


# DIETARY STATISTICS

col1, col2, col3 = st.columns(3)

col1.metric(
    "Allowed Ingredients",
    sum(
        status == "Allowed"
        for status in ingredients.values()
    )
)

col2.metric(
    "Conditional Ingredients",
    sum(
        status == "Conditional"
        for status in ingredients.values()
    )
)

col3.metric(
    "Restricted Ingredients",
    sum(
        status == "Avoid"
        for status in ingredients.values()
    )
)


st.divider()


# INGREDIENT SETTINGS

st.subheader("Ingredient Restrictions")

st.write(
    "Change ingredient classifications, add new "
    "ingredients, or remove existing restrictions."
)


ingredient_table = pd.DataFrame(
    [
        {
            "Ingredient": ingredient.title(),
            "Status": status
        }
        for ingredient, status in sorted(
            ingredients.items()
        )
    ],
    columns=["Ingredient", "Status"]
)


edited_table = st.data_editor(
    ingredient_table,
    column_config={
        "Ingredient": st.column_config.TextColumn(
            "Ingredient",
            required=True
        ),
        "Status": st.column_config.SelectboxColumn(
            "Dietary Status",
            options=[
                "Allowed",
                "Conditional",
                "Avoid"
            ],
            required=True
        )
    },
    num_rows="dynamic",
    hide_index=True,
    use_container_width=True,
    height=600,
    key=f"ingredients_{st.session_state.settings_version}"
)


st.divider()


# NUTRITIONAL RESTRICTIONS

st.subheader("Nutritional Restrictions")

col1, col2 = st.columns(2)


with col1:

    beef_limit = st.slider(
        "Beef Fat Restriction Threshold (%)",
        min_value=1,
        max_value=30,
        value=int(limits["beef_fat_percent"]),
        step=1,
        key=f"beef_{st.session_state.settings_version}"
    )

    st.caption(
        f"Beef containing {beef_limit}% fat "
        "or more will be restricted."
    )


with col2:

    yogurt_limit = st.slider(
        "Maximum Yogurt Fat Percentage (%)",
        min_value=0.0,
        max_value=10.0,
        value=float(limits["yogurt_fat_percent"]),
        step=0.5,
        key=f"yogurt_{st.session_state.settings_version}"
    )

    st.caption(
        f"Yogurt containing more than "
        f"{yogurt_limit}% fat will be restricted."
    )


st.divider()


# SAVE AND RESET SETTINGS

col1, col2 = st.columns(2)


with col1:

    if st.button(
        "💾 Save Dietary Settings",
        type="primary",
        use_container_width=True
    ):

        updated_ingredients = {}

        errors = []

        for _, row in edited_table.iterrows():

            if pd.isna(row["Ingredient"]):

                errors.append("Ingredient name is missing.")

                continue

            ingredient = str(
                row["Ingredient"]
            ).strip().lower()

            status = row["Status"]

            if not ingredient:

                errors.append("Ingredient name is empty.")

                continue

            if status not in [
                "Allowed",
                "Conditional",
                "Avoid"
            ]:

                errors.append(
                    f"Invalid status for {ingredient}."
                )

                continue

            if ingredient in updated_ingredients:

                errors.append(
                    f"Duplicate ingredient: {ingredient}"
                )

                continue

            updated_ingredients[ingredient] = status

        if errors:

            for error in errors:

                st.error(error)

        else:

            updated_settings = {
                "ingredients": updated_ingredients,
                "limits": {
                    "beef_fat_percent": beef_limit,
                    "yogurt_fat_percent": yogurt_limit
                }
            }

            save_settings(updated_settings)

            st.session_state.settings_version += 1

            st.session_state.settings_message = (
                "Dietary settings saved successfully!"
            )

            st.rerun()


with col2:

    if st.button(
        "↩ Reset to Default Settings",
        use_container_width=True
    ):

        reset_settings()

        st.session_state.settings_version += 1

        st.session_state.settings_message = (
            "Default dietary settings restored."
        )

        st.rerun()


if "settings_message" in st.session_state:

    st.success(
        st.session_state.pop("settings_message")
    )


st.divider()

st.info(
    "Your preferences are saved locally. "
    "Automatic menu reclassification will be "
    "connected in the next development step."
)

st.caption(
    "Dietary classifications reflect personal preferences "
    "and potential triggers, not guaranteed food tolerance."
)
