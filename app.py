import pandas as pd
import streamlit as sl

input_csv = sl.file_uploader("Upload csv file", type=['csv'])

if input_csv is not None:
    data = pd.read_csv(input_csv)

    with sl.container() as container:
        # User selects columns
        columns = sl.multiselect("Columns", data.columns, default=list(data.columns))  # Ensure default is a list
        rolling_average = sl.toggle("Rolling Average")

    #select the subset of columns the user wants to see.
    if columns:
        data_subset = data[columns]
    else:
        # Handle case where user might deselect all columns (though multiselect usually keeps at least one)
        data_subset = pd.DataFrame()


    if rolling_average and not data_subset.empty:
        # This operates only on the columns present in data_subset,
        # using numeric_only=True to handle non-numeric columns
        data_to_display = data_subset.rolling(20).mean(numeric_only=True).dropna()
    else:
        # If no rolling average, just display the original subset
        data_to_display = data_subset
        sl.sidebar.subheader("Multi-column Sorting Controls")

    sort_columns = sl.sidebar.multiselect("Select columns to sort by. Order matters", data_subset.columns)
    sort_order = sl.sidebar.radio("Sort order:", ("Ascending", "Descending"))
    #Display
    if not data_to_display.empty:
        if sl.sidebar.button("Apply Sort"):
            if sort_columns:
                ascending = True if sort_order == "Ascending" else False
                data_sorted = data_subset.sort_values(sort_columns, ascending=ascending)
                sl.write("Sorted DataFrame:")
                sl.dataframe(data_sorted)
            else:
                sl.sidebar.warning("Please select at least one column to sort")
    else:
        if columns and rolling_average:
            sl.warning(
                "Applying a rolling average to the selected columns resulted in an empty dataset (perhaps all selected columns were non-numeric or contained too many NaNs).")
        elif not columns:
            sl.info("Please select at least one column to display data.")


#Work in progress attempt to remove element "deploy" from menu bar
sl.markdown("""
    <style>
        .reportview-containerzz {
            margin-top: -2em;
        }
        .stAppDeployButton {
            margin-top: -2em;
        }
        #MainMenuz {visibility: hidden;}
        .stDeployButtonz {display:none;}
        footerz {visibility: hidden;}
        #stDecorationz {display:none;}
    </style>
""", unsafe_allow_html=True)
