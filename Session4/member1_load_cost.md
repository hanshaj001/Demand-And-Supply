# Tomato Supply Chain: Farmer Transport Data and Analysis

## 1. Dataset Overview

This dataset contains transport and sales information for 20 tomato
farmers from Benighat and Dhunibesi.

-   **Number of records:** 20
-   **Number of columns:** 6
-   **Missing values:** 0
-   **Duplicate rows:** 0

## 2. Raw Dataset

  ------------------------------------------------------------------------------
  Farmer ID  Village     Buyer Type      Transported     Transport     Sold (kg)
                                                (kg) Cost (NPR/kg) 
  ---------- ----------- ------------- ------------- ------------- -------------
  TF01       Benighat    Wholesaler              285          6.39           225

  TF02       Benighat    Cooperative             191          5.69           480

  TF03       Dhunibesi   Collector               155          4.26           544

  TF04       Benighat    Cooperative             562          5.29           322

  TF05       Dhunibesi   Wholesaler              398          3.31           334

  TF06       Benighat    Collector               680          3.75           461

  TF07       Dhunibesi   Wholesaler              593          3.12           398

  TF08       Dhunibesi   Collector               558          3.05           297

  TF09       Dhunibesi   Wholesaler              631          3.03           329

  TF10       Dhunibesi   Wholesaler              312          3.21           379

  TF11       Dhunibesi   Wholesaler              124          3.47           490

  TF12       Benighat    Cooperative             383          5.45           404

  TF13       Benighat    Collector               245          6.00           369

  TF14       Benighat    Wholesaler              580          4.40           217

  TF15       Benighat    Wholesaler              237          5.99           381

  TF16       Dhunibesi   Wholesaler              732          2.66           452

  TF17       Dhunibesi   Collector               362          3.41           399

  TF18       Dhunibesi   Wholesaler              529          3.47           222

  TF19       Benighat    Cooperative             344          5.99           320

  TF20       Benighat    Wholesaler              630          4.04           356
  ------------------------------------------------------------------------------

## 3. Data Quality Check

The dataset has 20 rows and 6 columns. There are no blank cells and no
duplicate full records. However, TF11 should be checked because the
quantity sold (490 kg) is greater than the quantity transported (124
kg). This may be a data-entry issue or may reflect a difference in how
the two quantities were recorded.

## 4. Average Transport Cost

### Simple Mean

The simple mean gives equal weight to every farmer:

\[ `\text{Simple mean}`{=tex} =
`\frac{\sum \text{transport cost per kg}}{20}`{=tex} \]

**Result: NPR 4.30 per kg**

### Weighted Mean

The weighted mean gives more weight to farmers who transported larger
quantities:

\[ `\text{Weighted mean}`{=tex} =
`\frac{\sum(\text{transport cost per kg} \times \text{transported kg})}`{=tex}
{`\sum `{=tex}`\text{transported kg}`{=tex}} \]

**Result: NPR 4.04 per kg**

The weighted mean is lower because larger loads in this dataset are
generally associated with lower transport costs per kilogram.

## 5. Selected Farmer Examples

  -----------------------------------------------------------------------
  Farmer         Transported    Cost per kg Estimated Trip           Sold
                                            Transport Cost 
  ----------- -------------- -------------- -------------- --------------
  TF16                732 kg       NPR 2.66   NPR 1,947.12         452 kg

  TF03                155 kg       NPR 4.26     NPR 660.30         544 kg

  TF11                124 kg       NPR 3.47     NPR 430.28         490 kg
  -----------------------------------------------------------------------

Estimated trip transport cost is calculated as transported quantity
multiplied by transport cost per kilogram.

-   **TF16:** Transported the largest load among these examples (732
    kg), with a cost of NPR 2.66/kg and an estimated trip transport cost
    of NPR 1,947.12.
-   **TF03:** Transported 155 kg at NPR 4.26/kg, giving an estimated
    trip transport cost of NPR 660.30.
-   **TF11:** Transported 124 kg at NPR 3.47/kg, giving an estimated
    trip transport cost of NPR 430.28. The recorded sold quantity is 490
    kg, which is greater than the transported quantity and should be
    verified.

## 6. Relationship Between Load and Transport Cost

### Expected Relationship

Before plotting the data, a negative relationship can be expected: as
the transported quantity increases, transport cost per kilogram may
decrease. One possible explanation is that fixed trip expenses are
shared across a larger quantity of tomatoes.

### Pearson Correlation Results

  Statistic                             Result
  ----------------------------------- --------
  Pearson correlation (r)                -0.50
  p-value                                0.025
  Sample size (n)                           20
  Coefficient of determination (r²)       0.25

### Interpretation

There is a moderate negative association between transported quantity
and transport cost per kilogram among the 20 farmers. Larger transported
quantities generally tend to be associated with lower transport costs
per kilogram. The relationship is statistically significant at the 5%
level (p = 0.025).

The correlation does not prove that increasing the transported quantity
causes transport cost per kilogram to decrease. Other factors may also
be related to transport cost.

## 7. Other Factors That May Be Related to Transport Cost

-   Distance between the farm and the wholesale market.
-   Road condition and accessibility.
-   Type, size, and capacity of the vehicle.
-   Fuel efficiency and fuel prices.
-   Whether the farmer shares a vehicle or hires it alone.
-   Route selection and travel time.
-   Loading and unloading expenses.
-   Negotiated transport rates and bargaining power.
-   Seasonal demand for transport services.

## 8. Recommendations

1.  Farmers can coordinate deliveries to combine smaller loads where
    practical.
2.  Farmers may share vehicles to make better use of vehicle capacity.
3.  Transport arrangements and rates can be compared before dispatch.
4.  Better vehicle utilization may help reduce transport expenses per
    kilogram.
5.  Farmers and data collectors should record transported and sold
    quantities consistently and verify unusual values such as TF11.

## 9. Recommended Academic Wording

Instead of writing:

> Transported quantity strongly affects transportation cost.

Use:

> Transported quantity is moderately negatively associated with
> transportation cost per kilogram.

Another suitable sentence is:

> Larger transported loads are generally associated with lower
> transportation costs per kilogram in this sample.

**Important:** Use the phrase "is associated with" rather than "causes"
or "affects" when describing this correlation, because the analysis
shows association, not causation.
