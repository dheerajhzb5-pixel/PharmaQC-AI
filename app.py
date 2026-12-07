
# =========================================================
# PHARMAQC AI
# Pharmaceutical Quality Control Assistant
# Developer: Dheeraj Kumar
# Version: 1.0
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="PharmaQC AI",
    page_icon="🧪",
    layout="wide"
)

# ---------------- APPLICATION HEADER ----------------

st.title("🧪 PharmaQC AI")

st.subheader(
    "Intelligent Pharmaceutical Quality Control System"
)

st.write(
    "A Python-based platform for pharmaceutical "
    "Quality Control, analytical calculations and R&D support."
)

st.divider()
# ---------------- GLOBAL PRODUCT INFORMATION ----------------

st.subheader("📋 Global Product Information")

col1, col2, col3 = st.columns(3)

with col1:
    global_drug_name = st.text_input(
        "Drug / Product Name",
        placeholder="Example: Paracetamol Tablets",
        key="global_drug_name"
    )

with col2:
    global_batch_number = st.text_input(
        "Batch Number",
        placeholder="Example: PCM001",
        key="global_batch_number"
    )

with col3:
    global_product_strength = st.number_input(
        "Product Strength (mg)",
        min_value=0.01,
        value=500.0,
        step=0.01,
        key="global_product_strength"
    )

st.divider()

# ---------------- PRODUCT PROFILE CHANGE PROTECTION ----------------

current_profile_signature = (
    st.session_state.get("global_drug_name", "").strip(),
    st.session_state.get("global_batch_number", "").strip(),
    float(st.session_state.get("global_product_strength", 500.0))
)

previous_profile_signature = st.session_state.get("active_product_signature")

if previous_profile_signature is not None and previous_profile_signature != current_profile_signature:
    # Remove results belonging to the previous product or batch.
    for result_key in (
        "assay_result",
        "dissolution_result",
        "oos_oot_result",
        "stability_result"
    ):
        st.session_state.pop(result_key, None)

    # Clear report widget values so old results cannot remain visible.
    for report_key in (
        "report_drug_input", "report_batch_input", "report_strength_input",
        "report_storage_input", "report_assay_input", "report_assay_lower_input",
        "report_assay_upper_input", "report_assay_status_input",
        "report_tablets_input", "report_dissolution_input", "report_sd_input",
        "report_dissolution_status_input", "report_oos_input", "report_oot_input",
        "report_initial_assay_input", "report_final_stability_input",
        "report_retention_input", "report_stability_status_input"
    ):
        st.session_state.pop(report_key, None)

    st.session_state.pop("report_loaded_profile_signature", None)
    st.session_state.pop("report_loaded_storage_signature", None)
    st.session_state.pop("report_loaded_results_signature", None)

st.session_state["active_product_signature"] = current_profile_signature

# ---------------- SIDEBAR ----------------

st.sidebar.title("PharmaQC AI")
st.sidebar.caption("Pharmaceutical Laboratory Assistant")

menu = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Assay Analysis",
        "Dissolution Analysis",
        "OOS / OOT Detection",
        "Stability Analysis",
        "Reports",
        "About"
    ]
)

# =========================================================
# 1. DASHBOARD
# =========================================================

if menu == "Dashboard":

    st.header("Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Modules", "6")
    col2.metric("System Status", "Active")
    col3.metric("Version", "1.0")

    st.divider()

    st.subheader("Available Pharmaceutical Modules")

    col1, col2 = st.columns(2)

    with col1:

        st.info("🧪 ASSAY ANALYSIS")
        st.write("Calculate pharmaceutical assay results.")

        st.info("💊 DISSOLUTION ANALYSIS")
        st.write("Evaluate drug release profiles.")

        st.info("⚠️ OOS / OOT DETECTION")
        st.write("Identify results requiring investigation.")

    with col2:

        st.info("🌡️ STABILITY ANALYSIS")
        st.write("Monitor pharmaceutical stability data.")

        st.info("📊 REPORT GENERATION")
        st.write("Generate analytical reports.")

        st.info("🤖 AI ASSISTANCE")
        st.write("Future AI-based laboratory assistance.")

    st.success("PharmaQC AI dashboard is running successfully.")

# =========================================================
# 2. ASSAY ANALYSIS
# =========================================================


# =========================================================
# ADVANCED ASSAY ANALYSIS MODULE
# =========================================================



elif menu == "Assay Analysis":

    st.header("🧪 Advanced Pharmaceutical Assay Analysis")

    st.write(
        "Calculate assay percentage using sample and "
        "reference standard analytical responses."
    )

    st.info(
        "Educational calculation model. Confirm the formula "
        "and acceptance criteria against your approved analytical method."
    )

    st.subheader("1. Product Information")

    drug_name = st.session_state.get("global_drug_name", "").strip()
    batch_number = st.session_state.get("global_batch_number", "").strip()
    label_claim = float(st.session_state.get("global_product_strength", 500.0))

    st.write("Drug / Product Name:", drug_name or "Not entered")
    st.write("Batch Number:", batch_number or "Not entered")
    st.write(f"Product Strength: {label_claim:.2f} mg")

    st.divider()

    
    st.subheader("2. Analytical Data")

    col1, col2 = st.columns(2)

    with col1:

        sample_area = st.number_input(
            "Sample Peak Area",
            min_value=0.01,
            value=98000.0
        )

        sample_weight = st.number_input(
            "Sample Weight (mg)",
            min_value=0.01,
            value=100.0
        )

        sample_dilution = st.number_input(
            "Sample Dilution Factor",
            min_value=0.01,
            value=10.0
        )

    with col2:

        standard_area = st.number_input(
            "Standard Peak Area",
            min_value=0.01,
            value=100000.0
        )

        standard_weight = st.number_input(
            "Standard Weight (mg)",
            min_value=0.01,
            value=100.0
        )

        standard_potency = st.number_input(
            "Standard Potency (%)",
            min_value=0.01,
            value=99.5
        )

        standard_dilution = st.number_input(
            "Standard Dilution Factor",
            min_value=0.01,
            value=10.0
        )

    st.divider()

   
   
    st.subheader("3. Assay Acceptance Limits")

    col1, col2 = st.columns(2)

    with col1:
        lower_limit = st.number_input(
            "Lower Assay Limit (%)",
            min_value=0.01,
            value=95.0
        )

    with col2:
        upper_limit = st.number_input(
            "Upper Assay Limit (%)",
            min_value=0.01,
            value=105.0
        )

    st.caption(
        "Enter the acceptance limits specified in the "
        "applicable approved product specification."
    )

    st.divider()



    if st.button("Calculate Assay", type="primary"):

        if lower_limit >= upper_limit:

            st.error(
                "Invalid specification: the upper limit "
                "must be greater than the lower limit."
            )

        else:

            assay = (
                (sample_area / standard_area)
                * (standard_weight / sample_weight)
                * (standard_potency / 100)
                * (sample_dilution / standard_dilution)
                * 100
            )

            estimated_content = label_claim * assay / 100

            st.subheader("4. Calculation Results")

            st.metric(
                "Calculated Assay",
                f"{assay:.2f}%"
            )

            st.write("Drug Name:", drug_name or "Not entered")
            st.write("Batch Number:", batch_number or "Not entered")

            st.write(
                f"Label Claim: {label_claim:.2f} mg"
            )

            st.write(
                f"Estimated Drug Content: {estimated_content:.2f} mg"
            )

            st.divider()

            st.subheader("5. Specification Evaluation")

            st.write(
                f"Specified Range: {lower_limit:.2f}% – "
                f"{upper_limit:.2f}%"
            )

            if lower_limit <= assay <= upper_limit:

                specification_status = "Within Specified Limits"

                st.success(
                    "Assay result is within the entered "
                    "acceptance limits."
                )

            else:

                specification_status = "Outside Specified Limits"

                st.error(
                    "Assay result is outside the entered "
                    "acceptance limits. Investigation is required."
                )

            # Save assay results for the Reports module
            st.session_state["assay_result"] = {
                "completed_at": time.time(),
                "drug_name": drug_name,
                "batch_number": batch_number,
                "label_claim": label_claim,
                "assay": round(assay, 2),
                "lower_limit": lower_limit,
                "upper_limit": upper_limit,
                "status": specification_status
                
            }
            st.success("Assay result saved for QC reporting.")

            st.metric(
                "Specification Status",
                specification_status
            )

            st.caption(
                "This is an educational screening result, not a "
                "formal OOS investigation or batch-release decision."
            )

            result_data = pd.DataFrame([{
                "Drug Name": drug_name,
                "Batch Number": batch_number,
                "Label Claim (mg)": label_claim,
                "Sample Peak Area": sample_area,
                "Standard Peak Area": standard_area,
                "Sample Weight (mg)": sample_weight,
                "Standard Weight (mg)": standard_weight,
                "Standard Potency (%)": standard_potency,
                "Sample Dilution Factor": sample_dilution,
                "Standard Dilution Factor": standard_dilution,
                "Assay (%)": round(assay, 2),
                "Lower Limit (%)": lower_limit,
                "Upper Limit (%)": upper_limit,
                "Specification Status": specification_status
            }])

            st.download_button(
                label="Download Assay Result (CSV)",
                data=result_data.to_csv(index=False),
                file_name="assay_result.csv",
                mime="text/csv"
            )


# =========================================================
# 3. DISSOLUTION ANALYSIS
# =========================================================


elif menu == "Dissolution Analysis":

    st.header("💊 Advanced Dissolution Analysis")

    st.write(
        "Analyse dissolution profiles for multiple tablets, "
        "calculate mean drug release and standard deviation."
    )

    st.info(
        "Educational QC model. Confirm sampling, calculations "
        "and acceptance criteria against the approved test method."
    )

    st.subheader("1. Sampling Information")

    time_input = st.text_input(
        "Sampling Times (minutes)",
        value="5, 10, 15, 30, 45"
    )

    st.caption(
        "Enter sampling times separated by commas."
    )

    st.subheader("2. Individual Tablet Drug Release")

    st.write(
        "Enter percentage drug release for each tablet. "
        "Use one line per tablet and separate observations with commas."
    )

    release_input = st.text_area(
        "Drug Release Data (%)",
        value=(
            "20, 40, 65, 85, 95\n"
            "22, 42, 67, 87, 96\n"
            "19, 39, 63, 84, 94\n"
            "21, 41, 66, 86, 95\n"
            "20, 43, 64, 85, 97\n"
            "23, 40, 68, 88, 96"
        ),
        height=160
    )

    st.caption(
        "Example contains six tablets. You can enter between "
        "1 and 12 tablet profiles."
    )

    st.divider()

    if st.button("Analyse Dissolution", type="primary"):

        try:

            # Convert sampling times into numbers
            times = [
                float(x.strip())
                for x in time_input.split(",")
            ]

            # Read individual tablet profiles
            lines = [
                line.strip()
                for line in release_input.splitlines()
                if line.strip()
            ]

            releases = [
                [float(x.strip()) for x in line.split(",")]
                for line in lines
            ]

            # Input validation
            if not times:

                st.error("Please enter sampling times.")

            elif len(times) < 2:

                st.error("Enter at least two sampling times.")

            elif any(x < 0 for x in times):

                st.error("Sampling times cannot be negative.")

            elif times != sorted(times) or len(set(times)) != len(times):

                st.error(
                    "Sampling times must be in ascending order "
                    "without duplicates."
                )

            elif len(releases) < 1 or len(releases) > 12:

                st.error(
                    "Enter between 1 and 12 tablet profiles."
                )

            elif any(len(row) != len(times) for row in releases):

                st.error(
                    "Every tablet must have the same number "
                    "of observations as the sampling times."
                )

            elif any(
                value < 0
                for row in releases
                for value in row
            ):

                st.error("Drug release values cannot be negative.")

            else:

                # Convert observations into a DataFrame
                tablet_columns = {
                    f"Tablet {i + 1}": releases[i]
                    for i in range(len(releases))
                }

                individual_df = pd.DataFrame(
                    tablet_columns,
                    index=times
                )

                individual_df.index.name = "Time (min)"

                # Calculate mean and standard deviation
                mean_release = individual_df.mean(axis=1)

                sd_release = individual_df.std(
                    axis=1,
                    ddof=1
                ).fillna(0)

                summary_df = pd.DataFrame({
                    "Time (min)": times,
                    "Mean Drug Release (%)": mean_release.values,
                    "SD (%)": sd_release.values
                })
                # Save dissolution results for QC reporting
                st.session_state["dissolution_result"] = {
                    "completed_at": time.time(),
                    "drug_name": st.session_state.get("global_drug_name", "").strip(),
                    "batch_number": st.session_state.get("global_batch_number", "").strip(),
                    "product_strength": float(st.session_state.get("global_product_strength", 500.0)),
                    "tablet_count": len(releases),
                    "final_mean_release": round(float(mean_release.iloc[-1]), 2),
                    "final_sd": round(float(sd_release.iloc[-1]), 2),
                    "final_time": float(times[-1]),
                    "status": "Calculated - Review Required"
                }

                st.success("Dissolution results saved for QC reporting.")

                st.subheader("3. Dissolution Summary")

                st.metric(
                    "Number of Tablets Analysed",
                    len(releases)
                )

                st.dataframe(
                    summary_df.round(2),
                    use_container_width=True
                )

                st.divider()

                st.subheader("4. Dissolution Profile")

                fig, ax = plt.subplots(figsize=(9, 5))

                # Plot individual tablet profiles
                for i in range(len(releases)):

                    ax.plot(
                        times,
                        releases[i],
                        marker="o",
                        linestyle="--",
                        alpha=0.55,
                        label=f"Tablet {i + 1}"
                    )

                # Plot mean profile with SD error bars
                ax.errorbar(
                    times,
                    mean_release,
                    yerr=sd_release,
                    marker="o",
                    linewidth=2.5,
                    capsize=4,
                    label="Mean ± SD"
                )

                ax.set_xlabel("Sampling Time (minutes)")
                ax.set_ylabel("Drug Release (%)")
                ax.set_title("Multiple Tablet Dissolution Profile")
                ax.grid(True)
                ax.legend()

                st.pyplot(fig)

                plt.close(fig)

                st.divider()

                st.subheader("5. Individual Tablet Results")

                display_df = individual_df.reset_index()

                st.dataframe(
                    display_df.round(2),
                    use_container_width=True
                )

                # Download summary report
                st.download_button(
                    label="Download Summary CSV",
                    data=summary_df.to_csv(index=False),
                    file_name="dissolution_summary.csv",
                    mime="text/csv"
                )

                # Download individual tablet data
                st.download_button(
                    label="Download Individual Tablet Data CSV",
                    data=display_df.to_csv(index=False),
                    file_name="dissolution_individual_data.csv",
                    mime="text/csv"
                )

                st.success(
                    "Dissolution analysis completed successfully."
                )

                st.caption(
                    "Mean and sample standard deviation are "
                    "descriptive statistics. No formal dissolution "
                    "specification or batch-release decision is made."
                )

        except ValueError:

            st.error(
                "Invalid input. Enter only numerical values, "
                "separated by commas."
            )


# =========================================================
# 4. OOS / OOT DETECTION
# =========================================================


elif menu == "OOS / OOT Detection":

    st.header("⚠️ Advanced OOS / OOT Detection")

    st.write(
        "Screen pharmaceutical analytical results for "
        "potential specification failures and unusual trends."
    )

    st.info(
        "Educational QC screening tool. OOS and OOT flags "
        "require review under the applicable approved SOP."
    )

    st.subheader("1. Current Analytical Result")

    result = st.number_input(
        "Current Test Result (%)",
        value=98.0
    )

    col1, col2 = st.columns(2)

    with col1:
        lower = st.number_input(
            "Lower Specification Limit (%)",
            value=95.0
        )

    with col2:
        upper = st.number_input(
            "Upper Specification Limit (%)",
            value=105.0
        )

    st.divider()

    st.subheader("2. Historical QC Results")

    historical_input = st.text_input(
        "Enter Previous Test Results (%)",
        value="98, 99, 97, 100, 98",
        help="Enter at least three historical results, separated by commas."
    )

    threshold = st.number_input(
        "OOT Screening Threshold (Standard Deviations)",
        min_value=0.1,
        value=2.0,
        step=0.5
    )

    st.caption(
        "The default 2-SD threshold is an illustrative screening rule, "
        "not a validated or universally accepted OOT criterion."
    )

    st.divider()

    if st.button("Check OOS / OOT", type="primary"):

        if lower >= upper:

            st.error(
                "Invalid specification: upper limit must be "
                "greater than lower limit."
            )

        else:

            try:

                # Read historical observations
                historical = [
                    float(x.strip())
                    for x in historical_input.split(",")
                    if x.strip()
                ]

                if any(
                    not pd.notna(x) or x in (float("inf"), float("-inf"))
                    for x in historical
                ):

                    st.error(
                        "Historical results must contain finite numbers."
                    )

                else:

                    # OOS screening
                    if result < lower or result > upper:

                        oos_status = "Potential OOS"
                        st.error(
                            "Potential OOS: current result is "
                            "outside the entered specification limits."
                        )

                    else:

                        oos_status = "Within Specification"
                        st.success(
                            "Current result is within the entered "
                            "specification limits."
                        )

                    # OOT screening
                    oot_status = "Not Evaluated"
                    historical_mean = None
                    historical_sd = None
                    trend_lower = None
                    trend_upper = None

                    if len(historical) >= 3:

                        historical_series = pd.Series(historical)

                        historical_mean = historical_series.mean()
                        historical_sd = historical_series.std(ddof=1)

                        trend_lower = (
                            historical_mean - threshold * historical_sd
                        )

                        trend_upper = (
                            historical_mean + threshold * historical_sd
                        )

                        st.subheader("3. Historical Trend Analysis")

                        col3, col4 = st.columns(2)

                        with col3:
                            st.metric(
                                "Historical Mean",
                                f"{historical_mean:.2f}%"
                            )

                        with col4:
                            st.metric(
                                "Historical Standard Deviation",
                                f"{historical_sd:.2f}%"
                            )

                        st.write(
                            f"Illustrative trend band: "
                            f"{trend_lower:.2f}% to {trend_upper:.2f}%"
                        )

                        if (
                            result < trend_lower
                            or result > trend_upper
                        ):

                            oot_status = "Potential OOT"

                            st.warning(
                                "Potential OOT: current result falls "
                                "outside the historical screening band. "
                                "Review the trend and investigate as appropriate."
                            )

                        else:

                            oot_status = "No OOT Signal"

                            st.success(
                                "No OOT signal detected using the "
                                "selected screening threshold."
                            )

                        # Trend graph
                        st.subheader("4. QC Trend Graph")

                        trend_df = pd.DataFrame({
                            "Observation": list(
                                range(1, len(historical) + 1)
                            ),
                            "Historical Result (%)": historical
                        })

                        fig, ax = plt.subplots(figsize=(9, 5))

                        ax.plot(
                            trend_df["Observation"],
                            trend_df["Historical Result (%)"],
                            marker="o",
                            label="Historical Results"
                        )

                        ax.axhline(
                            historical_mean,
                            linestyle="--",
                            label="Historical Mean"
                        )

                        ax.axhline(
                            trend_upper,
                            linestyle=":",
                            label="Upper Trend Band"
                        )

                        ax.axhline(
                            trend_lower,
                            linestyle=":",
                            label="Lower Trend Band"
                        )

                        ax.scatter(
                            len(historical) + 1,
                            result,
                            marker="*",
                            s=180,
                            label="Current Result"
                        )

                        ax.set_xlabel("Observation Number")
                        ax.set_ylabel("Analytical Result (%)")
                        ax.set_title("Historical QC Trend")
                        ax.grid(True)
                        ax.legend()

                        st.pyplot(fig)

                        plt.close(fig)

                    else:

                        st.info(
                            "Enter at least three historical results "
                            "to perform OOT screening. OOS screening "
                            "has still been completed."
                        )

                    # Final screening summary
                    st.subheader("5. Screening Summary")

                    st.write("OOS Status:", oos_status)
                    st.write("OOT Status:", oot_status)
                    # Save OOS/OOT results for QC reporting
                    st.session_state["oos_oot_result"] = {
                        "completed_at": time.time(),
                        "drug_name": st.session_state.get("global_drug_name", "").strip(),
                        "batch_number": st.session_state.get("global_batch_number", "").strip(),
                        "product_strength": float(st.session_state.get("global_product_strength", 500.0)),
                        "current_result": float(result),
                        "lower_limit": float(lower),
                        "upper_limit": float(upper),
                        "oos_status": oos_status,
                        "oot_status": oot_status,
                        "historical_mean": (
                            round(float(historical_mean), 2)
                            if historical_mean is not None else None
                        ),
                        "historical_sd": (
                            round(float(historical_sd), 2)
                            if historical_sd is not None else None
                        ),
                        "threshold_sd": float(threshold)
                    }

                    st.success("OOS/OOT results saved for QC reporting.")
                    st.caption(
                        "These are preliminary screening outcomes. "
                        "They do not replace laboratory investigation, "
                        "statistical review, or approved SOP procedures."
                    )

                    # Download report
                    report_data = pd.DataFrame([{
                        "Current Result (%)": result,
                        "Lower Specification Limit (%)": lower,
                        "Upper Specification Limit (%)": upper,
                        "OOS Screening": oos_status,
                        "Historical Results (%)": ", ".join(
                            str(x) for x in historical
                        ),
                        "Historical Mean (%)": historical_mean,
                        "Historical SD (%)": historical_sd,
                        "OOT Threshold (SD)": threshold,
                        "OOT Screening": oot_status
                    }])

                    st.download_button(
                        label="Download OOS/OOT Report (CSV)",
                        data=report_data.to_csv(index=False),
                        file_name="oos_oot_report.csv",
                        mime="text/csv"
                    )

            except ValueError:

                st.error(
                    "Invalid historical data. Enter numerical values "
                    "separated by commas."
                )

# =========================================================
# 5. STABILITY ANALYSIS
# =========================================================


elif menu == "Stability Analysis":

    st.header("🌡️ Advanced Stability Analysis")

    st.write(
        "Evaluate pharmaceutical assay results across "
        "different stability study time points."
    )

    st.info(
        "This is an educational stability analysis model. Follow the "
        "approved stability protocol and applicable guidelines "
        "for actual pharmaceutical studies."
    )

    st.subheader("1. Product and Study Information")

    drug_name = st.session_state.get("global_drug_name", "").strip()
    batch_number = st.session_state.get("global_batch_number", "").strip()

    st.write("Drug / Product Name:", drug_name or "Not entered")

    st.write("Batch Number:", batch_number or "Not entered")
    storage_condition = st.text_input(
        "Storage Condition",
        value="25°C / 60% RH"
    )

    st.divider()

    st.subheader("2. Stability Study Data")

    months = st.text_input(
        "Study Time Points (Months)",
        value="0, 3, 6, 9, 12"
    )

    assay_values = st.text_input(
        "Assay Results (%)",
        value="100, 99, 98, 97, 96"
    )

    st.caption(
        "Enter matching time points and assay results, "
        "separated by commas."
    )

    st.divider()

    st.subheader("3. Stability Acceptance Limits")

    col1, col2 = st.columns(2)

    with col1:
        lower_limit = st.number_input(
            "Lower Stability Assay Limit (%)",
            min_value=0.01,
            value=90.0
        )

    with col2:
        upper_limit = st.number_input(
            "Upper Stability Assay Limit (%)",
            min_value=0.01,
            value=110.0
        )

    st.caption(
        "Enter the acceptance limits specified in the "
        "applicable approved stability protocol."
    )

    st.divider()

    if st.button("Analyse Stability", type="primary"):

        try:

            # Convert input values
            x = [
                float(v.strip())
                for v in months.split(",")
            ]

            y = [
                float(v.strip())
                for v in assay_values.split(",")
            ]

            # Input validation
            if len(x) != len(y) or len(x) < 2:

                st.error(
                    "Enter at least two matching time points "
                    "and assay observations."
                )

            elif any(
                not pd.notna(v) or v in (float("inf"), float("-inf"))
                for v in x + y
            ):

                st.error(
                    "Enter finite numerical values only."
                )

            elif any(v < 0 for v in x + y):

                st.error(
                    "Time points and assay results cannot be negative."
                )

            elif x != sorted(x) or len(set(x)) != len(x):

                st.error(
                    "Study time points must be in ascending order "
                    "without duplicates."
                )

            elif y[0] <= 0:

                st.error(
                    "Initial assay result must be greater than zero."
                )

            elif lower_limit >= upper_limit:

                st.error(
                    "Upper assay limit must be greater than "
                    "the lower assay limit."
                )

            else:

                # Calculate stability parameters
                initial_assay = y[0]

                retention = [
                    (value / initial_assay) * 100
                    for value in y
                ]

                assay_change = [
                    value - initial_assay
                    for value in y
                ]

                # Specification screening
                status = [
                    "Within Limits"
                    if lower_limit <= value <= upper_limit
                    else "Outside Limits"
                    for value in y
                ]

                # Create results DataFrame
                df = pd.DataFrame({
                    "Time (Months)": x,
                    "Assay (%)": y,
                    "Assay Retention (%)": retention,
                    "Change from Initial (Percentage Points)": assay_change,
                    "Specification Status": status
                })

                st.subheader("4. Stability Study Results")

                st.dataframe(
                    df.round(2),
                    use_container_width=True
                )

                # Summary metrics
                st.subheader("5. Stability Summary")

                col3, col4, col5 = st.columns(3)

                with col3:
                    st.metric(
                        "Initial Assay",
                        f"{initial_assay:.2f}%"
                    )

                with col4:
                    st.metric(
                        "Final Assay",
                        f"{y[-1]:.2f}%"
                    )

                with col5:
                    st.metric(
                        "Final Assay Retention",
                        f"{retention[-1]:.2f}%"
                    )

                st.write(
                    f"Mean Assay: {sum(y) / len(y):.2f}%"
                )

                st.write(
                    f"Storage Condition: {storage_condition}"
                )

                # Overall specification screening
                if all(
                    lower_limit <= value <= upper_limit
                    for value in y
                ):

                    st.success(
                        "All entered assay observations are "
                        "within the specified limits."
                    )

                else:

                    st.warning(
                        "One or more assay observations are "
                        "outside the entered limits. Review required."
                    )
                # Save stability results for QC reporting
                overall_stability_status = (
                    "Within Entered Limits"
                    if all(
                        lower_limit <= value <= upper_limit
                        for value in y
                    )
                    else "Outside Entered Limits"
                )

                st.session_state["stability_result"] = {
                    "completed_at": time.time(),
                    "drug_name": drug_name,
                    "batch_number": batch_number,
                    "storage_condition": storage_condition,
                    "initial_assay": round(float(initial_assay), 2),
                    "final_assay": round(float(y[-1]), 2),
                    "retention": round(float(retention[-1]), 2),
                    "lower_limit": float(lower_limit),
                    "upper_limit": float(upper_limit),
                    "status": overall_stability_status
                }

                st.success("Stability results saved for QC reporting.")
                st.divider()

                # Stability trend graph
                st.subheader("6. Stability Trend Graph")

                fig, ax = plt.subplots(figsize=(9, 5))

                ax.plot(
                    x,
                    y,
                    marker="o",
                    linewidth=2,
                    label="Assay Results"
                )

                ax.axhline(
                    lower_limit,
                    linestyle="--",
                    label="Lower Specification Limit"
                )

                ax.axhline(
                    upper_limit,
                    linestyle="--",
                    label="Upper Specification Limit"
                )

                ax.set_xlabel("Study Time (Months)")
                ax.set_ylabel("Assay (%)")
                ax.set_title("Pharmaceutical Stability Profile")
                ax.grid(True)
                ax.legend()

                st.pyplot(fig)

                plt.close(fig)

                st.divider()

                # CSV report
                report_data = df.copy()

                report_data.insert(
                    0,
                    "Drug Name",
                    drug_name
                )

                report_data.insert(
                    1,
                    "Batch Number",
                    batch_number
                )

                report_data["Storage Condition"] = storage_condition

                report_data["Lower Limit (%)"] = lower_limit
                report_data["Upper Limit (%)"] = upper_limit

                st.download_button(
                    label="Download Stability Report (CSV)",
                    data=report_data.to_csv(index=False),
                    file_name="stability_report.csv",
                    mime="text/csv"
                )

                st.success(
                    "Stability analysis completed successfully."
                )

                st.caption(
                    "This module provides descriptive trend analysis "
                    "and specification screening. It does not establish "
                    "shelf life, expiry date, or formal batch disposition."
                )

        except ValueError:

            st.error(
                "Please enter valid numerical values separated by commas."
            )

# =========================================================
# 6. REPORTS
# =========================================================


elif menu == "Reports":

    import io
    from xml.sax.saxutils import escape

    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        Table,
        TableStyle
    )
    # Retrieve saved QC results from session state
    assay_data = st.session_state.get("assay_result", {})
    dissolution_data = st.session_state.get("dissolution_result", {})
    oos_oot_data = st.session_state.get("oos_oot_result", {})
    stability_data = st.session_state.get("stability_result", {})

    st.header("📊 Pharmaceutical QC Report Centre")

    st.write(
        "Generate a consolidated pharmaceutical quality "
        "control report in PDF format."
    )

    st.info(
        "QC results are automatically retrieved from the individual "
        "analysis modules when available. All values remain editable. "
        "Verify every result against the original analytical records "
        "before generating the report."
    )

  
    st.subheader("1. Product Information")
    
    profile_signature = current_profile_signature

    if st.session_state.get("report_loaded_profile_signature") != profile_signature:
        st.session_state["report_drug_input"] = profile_signature[0]
        st.session_state["report_batch_input"] = profile_signature[1]
        st.session_state["report_strength_input"] = f"{profile_signature[2]:g} mg"
        st.session_state["report_loaded_profile_signature"] = profile_signature

    results_signature = (
        assay_data.get("completed_at", 0),
        dissolution_data.get("completed_at", 0),
        oos_oot_data.get("completed_at", 0),
        stability_data.get("completed_at", 0)
    )

    if st.session_state.get("report_loaded_results_signature") != results_signature:
        assay_status = assay_data.get("status", "")
        default_assay_status = (
            "Within Limits" if assay_status == "Within Specified Limits"
            else "Outside Limits" if assay_status == "Outside Specified Limits"
            else "Not Evaluated"
        )

        dissolution_status = dissolution_data.get("status", "Not Evaluated")
        if dissolution_status not in ("Not Evaluated", "Calculated - Review Required"):
            dissolution_status = "Not Evaluated"

        oos_status = oos_oot_data.get("oos_status", "Not Evaluated")
        if oos_status not in ("Not Evaluated", "Within Specification", "Potential OOS"):
            oos_status = "Not Evaluated"

        oot_status = oos_oot_data.get("oot_status", "Not Evaluated")
        if oot_status not in ("Not Evaluated", "No OOT Signal", "Potential OOT"):
            oot_status = "Not Evaluated"

        stability_status = stability_data.get("status", "Not Evaluated")
        if stability_status not in (
            "Not Evaluated", "Within Entered Limits",
            "Outside Entered Limits", "Requires Review"
        ):
            stability_status = "Not Evaluated"

        st.session_state["report_assay_input"] = float(assay_data.get("assay", 0.0))
        st.session_state["report_assay_lower_input"] = float(assay_data.get("lower_limit", 95.0))
        st.session_state["report_assay_upper_input"] = float(assay_data.get("upper_limit", 105.0))
        st.session_state["report_assay_status_input"] = default_assay_status

        st.session_state["report_tablets_input"] = int(dissolution_data.get("tablet_count", 0))
        st.session_state["report_dissolution_input"] = float(dissolution_data.get("final_mean_release", 0.0))
        st.session_state["report_sd_input"] = float(dissolution_data.get("final_sd", 0.0))
        st.session_state["report_dissolution_status_input"] = dissolution_status

        st.session_state["report_oos_input"] = oos_status
        st.session_state["report_oot_input"] = oot_status

        st.session_state["report_initial_assay_input"] = float(stability_data.get("initial_assay", 0.0))
        st.session_state["report_final_stability_input"] = float(stability_data.get("final_assay", 0.0))
        st.session_state["report_retention_input"] = float(stability_data.get("retention", 0.0))
        st.session_state["report_stability_status_input"] = stability_status

        st.session_state["report_loaded_results_signature"] = results_signature

    stability_signature = stability_data.get("completed_at", 0)
    if st.session_state.get("report_loaded_storage_signature") != stability_signature:
        st.session_state["report_storage_input"] = stability_data.get(
            "storage_condition", "25°C / 60% RH"
        )
        st.session_state["report_loaded_storage_signature"] = stability_signature

    col1, col2 = st.columns(2)

    with col1:

        report_drug = st.text_input(
            "Drug / Product Name",
            key="report_drug_input",
            placeholder="Example: Paracetamol Tablets"
        )

        report_batch = st.text_input(
            "Batch Number",
            key="report_batch_input",
            placeholder="Example: PCM001"
        )

        report_strength = st.text_input(
            "Product Strength",
            key="report_strength_input",
            placeholder="Example: 500 mg"
        )    
    with col2:

        report_analyst = st.text_input(
            "Analyst Name",
            placeholder="Enter analyst name"
        )

        report_date = st.date_input(
            "Report Date"
        )

        report_storage = st.text_input(
            "Storage Condition",
            key="report_storage_input"
        )

    st.divider()

   
    st.subheader("2. Assay Analysis Summary")

    col3, col4 = st.columns(2)

    with col3:

        report_assay = st.number_input(
            "Assay Result (%)",
            key="report_assay_input"
        )

        report_assay_lower = st.number_input(
            "Assay Lower Limit (%)",
            key="report_assay_lower_input"
        )

    with col4:

        report_assay_upper = st.number_input(
            "Assay Upper Limit (%)",
            key="report_assay_upper_input"
        )

    
        assay_status_options = [
            "Within Limits",
            "Outside Limits",
            "Not Evaluated"
        ]

        report_assay_status = st.selectbox(
            "Assay Screening Status",
            assay_status_options,
            key="report_assay_status_input"
        )
   
    st.divider()

    st.subheader("3. Dissolution Summary")

    col5, col6 = st.columns(2)

    with col5:

        report_tablets = st.number_input(
            "Number of Tablets",
            min_value=0,
            step=1,
            key="report_tablets_input"
        )

        report_dissolution = st.number_input(
            "Final Mean Dissolution (%)",
            min_value=0.0,
            format="%.2f",
            key="report_dissolution_input"
        )

    with col6:

        report_sd = st.number_input(
            "Final Standard Deviation",
            min_value=0.0,
            format="%.2f",
            key="report_sd_input"
        )

        dissolution_status_options = [
            "Not Evaluated",
            "Calculated - Review Required"
        ]

        report_dissolution_status = st.selectbox(
            "Dissolution Screening Status",
            dissolution_status_options,
            key="report_dissolution_status_input"
        )

    st.caption(
        "Dissolution results are automatically retrieved when available. "
        "Review them against the approved dissolution specification."
    )

    st.divider()


   
   
    st.subheader("4. OOS / OOT Screening Summary")

    col7, col8 = st.columns(2)

    oos_status_options = [
        "Not Evaluated",
        "Within Specification",
        "Potential OOS"
    ]

    with col7:

        report_oos = st.selectbox(
            "OOS Screening",
            oos_status_options,
            key="report_oos_input"
        )

    oot_status_options = [
        "Not Evaluated",
        "No OOT Signal",
        "Potential OOT"
    ]

    with col8:

        report_oot = st.selectbox(
            "OOT Screening",
            oot_status_options,
            key="report_oot_input"
        )



    st.divider()

  
   
    
    st.subheader("5. Stability Analysis Summary")

    col9, col10 = st.columns(2)

    with col9:

        report_initial_assay = st.number_input(
            "Initial Assay (%)",
            key="report_initial_assay_input"
        )

        report_final_stability = st.number_input(
            "Final Stability Assay (%)",
            key="report_final_stability_input"
        )

    with col10:

        report_retention = st.number_input(
            "Final Assay Retention (%)",
            key="report_retention_input"
        )

        stability_status_options = [
            "Not Evaluated",
            "Within Entered Limits",
            "Outside Entered Limits",
            "Requires Review"
        ]

        report_stability_status = st.selectbox(
            "Stability Review Status",
            stability_status_options,
            key="report_stability_status_input"
        )

    st.divider()

    st.subheader("6. Additional Observations")

    report_comments = st.text_area(
        "Comments / Observations",
        placeholder="Enter relevant QC observations..."
    )

    st.caption(
        "Verify all entered values and statuses against the "
        "original analytical records before generating the report."
    )

    if st.button("Generate QC PDF Report", type="primary"):

        if not report_drug.strip() or not report_batch.strip():

            st.error(
                "Please enter the product name and batch number."
            )

        elif report_assay_lower >= report_assay_upper:

            st.error(
                "Assay upper limit must be greater than lower limit."
            )

        else:

            try:

                # Create PDF in memory
                pdf_buffer = io.BytesIO()

                document = SimpleDocTemplate(
                    pdf_buffer,
                    pagesize=A4,
                    rightMargin=18 * mm,
                    leftMargin=18 * mm,
                    topMargin=18 * mm,
                    bottomMargin=18 * mm
                )

                styles = getSampleStyleSheet()

                title_style = ParagraphStyle(
                    "ReportTitle",
                    parent=styles["Title"],
                    alignment=TA_CENTER,
                    fontSize=18,
                    spaceAfter=12
                )

                section_style = ParagraphStyle(
                    "SectionHeading",
                    parent=styles["Heading2"],
                    fontSize=12,
                    spaceBefore=12,
                    spaceAfter=6
                )

                body_style = styles["BodyText"]

                story = []

                story.append(
                    Paragraph(
                        "PHARMAQC AI",
                        title_style
                    )
                )

                story.append(
                    Paragraph(
                        "Pharmaceutical Quality Control Report",
                        ParagraphStyle(
                            "Subtitle",
                            parent=body_style,
                            alignment=TA_CENTER
                        )
                    )
                )

                story.append(Spacer(1, 15))

                def add_section(title, rows):

                    story.append(
                        Paragraph(
                            escape(title),
                            section_style
                        )
                    )

                    table = Table(
                        [
                            [
                                Paragraph(
                                    f"<b>{escape(str(row[0]))}</b>",
                                    body_style
                                ),
                                Paragraph(
                                    escape(str(row[1])),
                                    body_style
                                )
                            ]
                            for row in rows
                        ],
                        colWidths=[65 * mm, 105 * mm]
                    )

                    table.setStyle(
                        TableStyle([
                            (
                                "BACKGROUND",
                                (0, 0),
                                (0, -1),
                                colors.whitesmoke
                            ),
                            (
                                "GRID",
                                (0, 0),
                                (-1, -1),
                                0.5,
                                colors.grey
                            ),
                            (
                                "VALIGN",
                                (0, 0),
                                (-1, -1),
                                "TOP"
                            ),
                            (
                                "LEFTPADDING",
                                (0, 0),
                                (-1, -1),
                                7
                            ),
                            (
                                "RIGHTPADDING",
                                (0, 0),
                                (-1, -1),
                                7
                            ),
                            (
                                "TOPPADDING",
                                (0, 0),
                                (-1, -1),
                                6
                            ),
                            (
                                "BOTTOMPADDING",
                                (0, 0),
                                (-1, -1),
                                6
                            )
                        ])
                    )

                    story.append(table)

                add_section(
                    "1. Product Information",
                    [
                        ("Product Name", report_drug),
                        ("Batch Number", report_batch),
                        ("Strength", report_strength),
                        ("Analyst", report_analyst),
                        ("Report Date", report_date),
                        ("Storage Condition", report_storage)
                    ]
                )

                add_section(
                    "2. Assay Analysis",
                    [
                        ("Assay Result", f"{report_assay:.2f}%"),
                        (
                            "Acceptance Range",
                            f"{report_assay_lower:.2f}% - "
                            f"{report_assay_upper:.2f}%"
                        ),
                        ("Screening Status", report_assay_status)
                    ]
                )

                add_section(
                    "3. Dissolution Analysis",
                    [
                        ("Number of Tablets", report_tablets),
                        (
                            "Final Mean Drug Release",
                            f"{report_dissolution:.2f}%"
                        ),
                        (
                            "Final Standard Deviation",
                            f"{report_sd:.2f}%"
                        ),
                        (
                            "Review Status",
                            report_dissolution_status
                        )
                    ]
                )

                add_section(
                    "4. OOS / OOT Screening",
                    [
                        ("OOS Screening", report_oos),
                        ("OOT Screening", report_oot)
                    ]
                )

                add_section(
                    "5. Stability Analysis",
                    [
                        (
                            "Initial Assay",
                            f"{report_initial_assay:.2f}%"
                        ),
                        (
                            "Final Assay",
                            f"{report_final_stability:.2f}%"
                        ),
                        (
                            "Final Assay Retention",
                            f"{report_retention:.2f}%"
                        ),
                        (
                            "Review Status",
                            report_stability_status
                        )
                    ]
                )

                add_section(
                    "6. Additional Observations",
                    [
                        (
                            "Comments",
                            report_comments if report_comments.strip()
                            else "No additional comments entered."
                        )
                    ]
                )

                story.append(Spacer(1, 18))

                story.append(
                    Paragraph(
                        "<b>Important Disclaimer:</b> This report is "
                        "generated by an educational software prototype. "
                        "It is not a validated GMP electronic record, "
                        "certificate of analysis, or batch-release document. "
                        "All data and conclusions require independent "
                        "verification against approved laboratory records "
                        "and procedures.",
                        body_style
                    )
                )

                document.build(story)

                pdf_buffer.seek(0)

                st.success(
                    "QC PDF report generated successfully!"
                )

                st.download_button(
                    label="Download QC Report (PDF)",
                    data=pdf_buffer.getvalue(),
                    file_name="PharmaQC_Quality_Report.pdf",
                    mime="application/pdf"
                )

            except Exception as e:

                st.error(
                    f"Report generation failed: {e}"
                )

# =========================================================
# 7. ABOUT
# =========================================================

elif menu == "About":

    st.header("About PharmaQC AI")

    st.write(
        "PharmaQC AI is an independently developed Python-based "
        "pharmaceutical Quality Control and R&D support application."
    )

    st.write("**Developer:** Dheeraj Kumar")

    st.write("**Programming Language:** Python")

    st.write("**Interface:** Streamlit")

    st.write("**Version:** 1.0")

    st.write(
        "Project purpose: Educational, analytical and research support."
    )

# ---------------- FOOTER ----------------

st.divider()


st.caption(
    "PharmaQC AI | Developed by Dheeraj Kumar | Version 1.0"
)

st.caption(
    "Educational prototype. Not validated for GMP release decisions."
)


