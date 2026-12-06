---
title: "How many hours can a dry cooler alone serve 45 °C liquid-cooled AI racks? Hourly limits at 30 data center hubs, 2000 to 2025 and 2036 to 2055"
author: |-
  Yazid Kaced\
  Hypocaust, independent researcher, France\
  ORCID: 0009-0009-1485-0640. Contact: yazid.kaced@hypocaust.dev
date: "{{status_line}}"
---

## Abstract

{{abstract_results}}

**Keywords:** liquid cooling; data center; dry cooler; free cooling; heat waves; adiabatic pre-cooling; climate change; modular data center.

## 1. Introduction

Racks for artificial intelligence now draw well above 100 kW. Nvidia gives about 120 kW for a GB200 NVL72 rack [@NVIDIA2026e] and a thermal design power of 227 kW at its highest GPU power setting (MaxP) for a Vera Rubin NVL72 rack [@NVIDIA2026a; @Lenovo2026a], and almost all of that heat leaves through cold plates fed with liquid. Because the chips tolerate warm coolant, the liquid can be cooled by outdoor air alone for most of the year. Nvidia's documentation gives a supply design point of 45 °C at the rack [@NVIDIA2026a]. At the launch of the Vera Rubin platform in January 2026, Nvidia's chief executive said that at 45 °C "no water chillers are necessary for data centers" [@Rev2026; @Brandom2026], and, according to news reports, the shares of several chiller makers closed about 1 to 7.5 % lower the next day [@Kopack2026], after intraday falls of up to 17 % [@Gray2026].

The same vendor is more careful in its written documents. Nvidia's DSX MaxLPS documentation says that a site in Ireland may need trim support only in the hottest part of the year, while a site in Arizona may need it for much of the year, with mechanical cooling in the hottest conditions [@NVIDIA2026a], and its technical blog adds that chillers "remain important during hot conditions and for resilience" [@McKenney2026]. Where that line falls depends on a simple fact of heat transfer. The coolant must reach the rack at 45 °C or below, but the heat passes through two exchangers before it reaches the air: the coolant distribution unit (CDU) between the rack loop and the facility loop, then the dry cooler. Each one needs a temperature difference to work. So the outdoor air must be several degrees colder than 45 °C, and how many degrees depends on the size of the equipment.

This question matters most for modular data centers, which are built in a factory and placed on a site in blocks of about one to a few megawatts. Their dry coolers sit on or next to the containers, so their coil area is limited, and they are often placed near homes, where night noise rules can cap fan speed. They are also sold to investors who compare sites across the world. For them the useful answer is not a yes or a no but a count: how many hours a year, at a given site and with a given design, the dry cooler cannot reject the full heat, how large the shortfall is, how long it lasts and what water an evaporative pre-cooler would use to cover it.

Earlier work answers parts of this question. Studies of free cooling for air-cooled rooms compared economizer types across world climates [@Gozcu2017] and mapped where outdoor air can cool servers directly [@Karamperidou2026]. Karamperidou et al. used hourly ERA5 reanalysis at 9,447 data center sites and found that the hours outside the recommended limits of temperature and humidity have grown since 1980, by up to 2 hours per day per decade in the tropics, and projected rises of more than 300 hours a year in most regions under very high emissions (SSP5-8.5 forcing) [@Karamperidou2026]. For warm-water liquid cooling, chiller-free test facilities (called chiller-less in those papers) were described more than a decade ago [@Iyengar2012; @David2012], with a dynamic model of their dry cooler [@Gao2015]. Two recent preprints are closer to our question. Zhang, Masanet and Wang solved for the rack inlet temperature that allows free cooling 99.5 % of the time, on typical weather years of 57 cities, and found that a 45 °C inlet allows it on 77.2 % of the world's land [@Zhang2026]. Jing ran an hourly plant model on twelve years of weather at operating AI data centers and found that the design of the loop, more than the climate, sets the size of the chillers [@Jing2026a; @Jing2026b]. We compare our results with Jing's on the closest comparable case in Section 6.8.

This paper does not claim the idea of a dry-bulb ceiling as new. What it adds is a set of choices made for the modular case and made explicit:

1. The chain from the rack to the air is written as three separate temperature differences (CDU, dry cooler, exhaust air drawn back into the coil), each derived from a design rating and corrected hour by hour for air density, fan speed and the coolant's glycol content (Section 2).
2. The weather is hourly at each hub from 2000 to 2025, corrected to a nearby weather station and checked against that station's own hours in the hottest and most humid hours (Section 3).
3. Besides the hours above the ceiling, we report the size of the shortfall, the longest run of days on which the chain rejects less than 90 % of the design heat for at least 4 hours and the next night cannot make up the deficit, and the water an evaporative pre-cooler would use (Section 4).
4. Mid-century weather (2036 to 2055) is built from five climate models under two scenarios (Section 3.5).
5. A variance-based sensitivity analysis separates the effect of the site from that of the design (Section 5).
6. The classes are tested against the plant assumptions that can move them at that site: the pad effectiveness and, with glycol in the loop, the glycol flow and the split of the CDU resistance. The classes of the middle plant, B, with water and with the coolant each hub needs (35 % propylene glycol where the air ever freezes), are also tested against the weather basis: each half of the fit years, another nearby station (at Singapore, Johannesburg, Hyderabad, Sydney, Ashburn and Frankfurt), Seletar's whole record at Singapore, a shift of the station-corrected weather to the height of the hub (at Johannesburg and at Hyderabad's other station), one report stream at a time at three hubs, another treatment of the reports in whole degrees, and the quality filter of the station reports. The fan sound law is tested on the hours of the night cuts (Section 6.9).

The code and the yearly results are published with this preprint, and the input data can be downloaded from their sources (see "Data and code").

## 2. The heat-rejection chain

Sections 2 to 5 describe the method. Claude, a large language model made by Anthropic, was used under the author's direction to write and run the code, to search for and check sources, and to draft the text; the author checked the method, the results and the text. The full statement is under "Author contributions and use of AI tools".

### 2.1 System

We model one block of 1 MW of IT power running at full load every hour of the year. A share $\phi_{liq}$ of the IT heat goes to the rack liquid loop, called the technology cooling system (TCS). The CDU, a plate heat exchanger, passes it to the facility water system (FWS), which carries it to a dry cooler: a finned-tube coil with fans, cooled by outdoor air. The rest of the IT heat, $1 - \phi_{liq}$, goes to the air inside the container and is removed by a small direct-expansion air conditioner (Section 2.6). Full load is a deliberate choice: Phase 1 asks how much heat the chain can reject, not how a real load would use it.

![The ceilings of the three archetypes. (a) Temperature stack at the design point, from the 45 °C rack limit down to the nominal ceiling: control margin, CDU approach, dry-cooler approach (in the color of the archetype) and recirculation. (b) Share of the design liquid heat that the chain (CDU, dry cooler and recirculation) can reject, against the site air temperature, with water and fans at full speed, at sea level (solid) and at 1,850 m (dashed).](../figures/out/fig1_chain.pdf){width=100%}

The rack supply may not exceed $T_{lim} = T_{TCS,max} - \Delta T_{ctrl}$, with $T_{TCS,max} = 45$ °C, the design point given in Nvidia's DSX MaxLPS documentation [@NVIDIA2026a], and a control margin $\Delta T_{ctrl} = 0.5$ °C. ASHRAE's liquid-cooling classes W17 to W45 and W+ name the supply temperature of the facility water, as listed by the Open Compute Project [@Wondimu2024]. The 45 °C here is the supply of the rack loop, on the other side of the CDU. That loop, the technology cooling system, has its own ASHRAE classes, S20 to S50, named by their supply temperature in °C [@Becker2026], so the design point corresponds to class S45. One CDU maker's white paper shows a server-side range of 30 to 45 °C [@TorresArango2025].

### 2.2 Temperature differences of the chain

At fixed flows and fixed fan speed, every temperature difference in the chain is proportional to the heat load. For a counterflow exchanger in which the hot stream leaves at the cold end, the energy balance and the definition of the effectiveness $\varepsilon$ give the cold-end approach

$$\Delta T_{app} = Q\left(\frac{1}{\varepsilon\,C_{min}} - \frac{1}{C_{hot}}\right), \tag{1}$$

where $Q$ is the heat flow and $C$ the capacity rates (W/K). In the CDU, the hot stream is the TCS, and the approach is the TCS supply minus the FWS supply. In the dry cooler, the hot stream is the FWS, and the approach is the FWS supply minus the air entering the coil.

Part of the warm exhaust air of the dry cooler can be drawn back into its intake. If a fraction $\alpha$ of the intake air is exhaust air, a mixing balance gives an intake temperature above the site air of

$$T_{in} - T_{site} = \kappa\,\frac{Q}{C_{air}}, \qquad \kappa = \frac{\alpha}{1-\alpha}. \tag{2}$$

Adding the three terms, the rack supply at full liquid load $Q_{des}$ is $T_{TCS,sup} = T_{site} + S$, with the approach stack

$$S = Q_{des}\,\left(R_{CDU} + R_{DC} + R_{rec}\right), \tag{3}$$

where each $R$ is the bracket of Eq. (1) or $\kappa/C_{air}$. The ceiling is the highest site temperature at which the full load is rejected, $T_{ceil} = T_{lim} - S$. Above it, at the highest allowed fan speed, the share of the design liquid heat that the chain can reject is

$$f = \mathrm{clip}\!\left(\frac{T_{lim} - T_{site}}{S},\,0,\,1\right). \tag{4}$$

Equation (4) is exact when $\varepsilon$ and the capacity rates do not change with the load, which holds at fixed flows and fan speed. It is the reading of the ceiling we use: at full fan speed, a site temperature of $T_{ceil} + 1$ °C leaves a share $1/S$ of the heat without a path to the air.

### 2.3 Three design archetypes

The design temperature differences set the ceiling at sea level. They are design choices, not physical constants, and we test them in Section 5. We use three archetypes (Table 1):

- **A, compact**: CDU approach 4.5 °C, dry-cooler approach 8 °C, recirculation 1.5 °C. Nominal ceiling 30.5 °C.
- **B, baseline**: 4, 6 and 1 °C. Nominal ceiling 33.5 °C.
- **C, oversized**: 3, 4.5 and 0.5 °C. Nominal ceiling 36.5 °C.

The Open Compute Project rates CDUs at an approach of 5 °C [@Wondimu2024], and one CDU maker's white paper gives 2 to 4 °C as the "state of the art" [@TorresArango2025]. Our CDU approaches of 3 to 4.5 °C lie between these two figures. The dry-cooler approaches are tighter than the standard rating point and the maker's selection cited here. The standard rating condition for dry coolers (EN 1048, Eurovent SC15) has air at 25 °C and fluid leaving at 35 °C, an approach of 10 °C [@Euroventnd; @ThermoKey2026], and one manufacturer's selection, for 516 kW with 30 % ethylene glycol cooled from 55 to 42 °C by air at 32 °C, also shows a 10 °C approach [@Kelvion2023]. So archetypes A to C assume a larger coil per kilowatt than a catalog unit at its rating point, and we add the 10 °C approach as a case of its own (B with catalog dry cooler). The recirculation of 0.5 to 1.5 °C is a low assumption: in one field test on process air coolers in a crosswind, hot exhaust from neighboring units made up 13.6 % of the air entering another unit and raised its intake by 2.8 to 3.9 °C [@Gunter1971]. On a site with several dry coolers, this adds to each unit's own recirculation. We test a poor layout as a case of its own: B with a total recirculation of 3.5 °C instead of 1 °C ("layout"). We give that test only as an order of magnitude: a rise in °C depends on the air rise of the coolers, and those process coolers are not ours.

The nominal ceilings are therefore inputs, not results: for B, $44.5 - 4 - 6 - 1 = 33.5$ °C. They hold for the rating air at 35 °C. At the ceiling itself, the air is colder (A, B) or warmer (C) than that, so its density, and with it the air mass flow, differs a little, and the model gives {{ceiling_A_0}}, {{ceiling_B_0}} and {{ceiling_C_0}} °C in dry air at sea level. With 35 % propylene glycol in the FWS, they fall to {{ceiling_A_pg35}}, {{ceiling_B_pg35}} and {{ceiling_C_pg35}} °C, and with 35 % ethylene glycol to {{ceiling_A_eg35}}, {{ceiling_B_eg35}} and {{ceiling_C_eg35}} °C. What the model adds is how the ceiling moves with the air density, the fan speed and the coolant, and how many hours of real weather fall above it.

{{table1}}

### 2.4 Off-design corrections

Each design approach is inverted into a conductance $UA$ with the counterflow $\varepsilon$-NTU relation at the rating condition (water in both loops, air at 35 °C and 101.325 kPa, fans at full speed, design temperature rises of 10 °C on both liquid loops and 8 to 12 °C on the air). Every hour, the model then changes the following.

- **Air density and fan speed.** Fans move a volume of air, so the air mass flow scales with $\rho\,\omega$, where $\rho$ is the density of the moist site air at the local pressure and $\omega$ the fan speed ratio. The capacity rate of the air uses the heat capacity of moist air, $c_p = c_{p,da}\,(1 + 1.849\,w)/(1 + w)$ per kg of moist air, where $w$ is the humidity ratio and 1.849 the ratio of the heat capacities of water vapor and dry air. The air-side film resistance scales as $(\rho\,\omega)^{-m}$ with $m = 0.62$, and it holds a share $\beta_{air} = 0.78$ of the coil resistance at design, with 3 % for fouling and the wall, and the rest on the tube side. Both values are assumptions of this study. For comparison, the wavy-louvered fin correlation of Wang, Tsai and Lu [@Wang1998], as given in the ACHP documentation [@ACHPnd], which we read instead of the paper, gives an exponent of about 0.52 to 0.59 for usual fin pitches (our derivation). We found no source for the share. Both are varied in Section 5.
- **Coolant.** With 35 % propylene glycol or 35 % ethylene glycol by mass in the FWS, the pumps keep their volume flow, the capacity rate follows $\rho c_p$, and the film coefficients on the tube side of the dry cooler and on the FWS side of the CDU follow the fluid properties. The properties come from CoolProp [@Bell2014], whose ethylene and propylene glycol mixtures are fitted to the data of Melinder [@Melinder2010], as the CoolProp documentation states, and they are taken at a fixed {{tube_t_prop}} °C. In the dry cooler, the tubes have an inner diameter of {{tube_d_mm}} mm and a velocity of {{tube_v}} m/s at the design flow, both assumptions. The tube side uses the Gnielinski correlation [@Gnielinski1975; @Petukhov1970] above a Reynolds number of {{re_turb}}, and below it a linear blend toward the laminar value at 2,300, proposed by Gnielinski [@Gnielinski2013] as reproduced by Meyer et al. [@Meyer2019]. The flow is turbulent in every case of Section 6 (Reynolds number {{re_tube_water}} with water, {{re_tube_pg35}} with 35 % propylene glycol and {{re_tube_pg35_flow090}} with the same glycol at 10 % less flow, the lowest glycol flow tested in Section 6.9). Only the low corner of Table 3 (40 % propylene glycol at 0.6 m/s, {{re_tube_sobol_min}}) reaches the blend. The CDU is a plate exchanger whose film coefficients follow a Reynolds exponent of 0.7, and its resistance is split equally between its two sides, an assumption we vary in Section 6.9.
- **Night noise limits.** When a site must lower its fan sound power by $\Delta L_W$ between 22:00 and 06:00 local time, the fan speed is capped at $\omega = 10^{-\Delta L_W/50}$, from $\Delta L_W = 50\log_{10}(N_2/N_1)$, the law one fan maker gives for axial fans, with a condenser fan as its example [@ebmpapst2017]. The fifth-power rule goes back to tests on full-scale fans [@Heidmann1973]. Section 6.9 repeats the night cuts with a law of 60 dB per decade of speed. A cut of 5 dB gives $\omega = 0.79$, and 10 dB gives 0.63. We do not model any particular rule: the cases of 5 and 10 dB stand for a site near homes, where night limits are stricter [@Bundesregierung1998].
- **Urban heat.** The case "suburban" adds 1 °C to the site temperature by day, from {{uhi_day_from}} to {{uhi_day_to}} local time (a shorter day than the 06:00 to 22:00 of Section 4.1), and 2 °C in the other hours. The case "dense urban" adds 1.8 °C by day and 3.5 °C in the other hours. These offsets are an assumption of this study, and no review supports them: measurements over 342 European cities during the 2019 heat wave gave a mean urban excess of 0.05 °C by day and 0.47 °C by night [@Venter2021], and ERA5-Land already holds part of the urban effect [@Yu2026]. We keep them as sensitivity cases only and leave them out of the realistic case (water or 35 % propylene glycol by hub, Section 6.3).

At altitude, the lower air density cuts the air mass flow, which widens the dry-cooler approach and the recirculation term. The ceiling of B falls from {{ceiling_B_0}} °C at sea level to {{ceiling_B_1850}} °C at 1,850 m, the height of the Cheyenne site (Figure 1).

### 2.5 Evaporative pre-cooling

Two pre-coolers can wet the intake air when the site is above the ceiling: a wetted pad (effectiveness 0.85, airflow reduced by 4 % by the pad) and high-pressure misting (effectiveness 0.70). For the cellulose pads usual on dry coolers, the open sources disagree. On one maker's data sheet, which does not state the air conditions of its test, an effectiveness of 0.85 corresponds to a pad 90 mm deep at a face velocity of 1.0 m/s, 100 mm at about 1.8 m/s (interpolated) or 120 mm at 2.5 m/s, with a wet pressure drop of about 12 to 100 Pa [@Filtex2023]. On the fit of manufacturer data used by EnergyPlus [@EnergyPlusnd], it corresponds to a pad of about 200 mm at 1 m/s (our evaluation of the fit). Four cellulose pads of 50 and 100 mm, tested in a wind tunnel in a study of greenhouse cooling, gave 0.64 to 0.70 at 1 to 1.5 m/s [@Franco2014], and PVC sponge pads of 150 mm gave 0.77 to 0.86 [@Liao2002]. So 0.85 assumes a pad at least 90 mm deep at 1 m/s on the maker's sheet, or about 200 mm on the EnergyPlus fit, and deeper as the face velocity rises. It lies above these four pads and within the range of the maker's sheet, whose deeper pads or lower face velocities give more. Section 6.9 tests 0.70 and 0.90, and 0.65, close to these four pads. The misting value has no source; we also run it at 0.5 and 0.8 (Section 6.5). The pre-cooler is modulated: it lowers the intake air by

$$\delta = \min\left[\varepsilon_{ad}\,(T_{site} - T_{wb}),\;\max(0,\;T_{site} - T_{ceil,ad})\right], \tag{5}$$

that is, just enough to bring the air leaving the pad to the ceiling $T_{ceil,ad}$ of the plant with its pad, and no more than the wet bulb $T_{wb}$ allows. The wet bulb is the thermodynamic one, solved from the enthalpy balance of adiabatic saturation at the local pressure, with Buck's equation for the saturation pressure [@Buck1981] and the coefficients of its 1996 revision [@BuckResearch2012]. The enhancement factor, $1.0007 + 3.46\times10^{-6}\,P$ with $P$ in hPa, is the form attributed to Buck (1981), which we could not open. The 1996 revision gives a form that also depends on temperature. Over 15 test states of the air, the wet bulb agrees with CoolProp's humid-air functions [@Bell2014] within 0.1 °C. The pad cools the outdoor air only: we assume that the exhaust drawn back into the intake reaches the coil without crossing the pad. The air leaves the pad at $T_{pad,out} = T_{site} - \delta$, and the coil sees

$$T_{coil,in} = T_{pad,out} + \kappa\,\frac{Q}{C_{air}}. \tag{6}$$

On a dry cooler whose whole intake face is covered by pads, the recirculated air would cross the pad too, and the coil inlet and the hours above the ceiling would be lower. Our layout is therefore the cautious one. With a pad, the density and the heat capacity of the air are those of the air leaving the pad, cooler and more humid than the site air. Since the drop $\delta$ of Eq. (5) depends on the ceiling, which depends on these properties, they are found by a short fixed-point iteration. This density stands in for the density at the fan, which moves a fixed volume. When the pad is modulated, that is, wetted less than fully, it brings the air leaving it exactly to the ceiling and leaves no deficit.

The water evaporated is the sensible heat removed from that air divided by the latent heat at the wet bulb. The water withdrawn is larger, and we multiply by an assumed factor. A recirculating pad run at three cycles of concentration, with an extra 8 % of the evaporated water dumped, gives $3/(3-1) + 0.08 = 1.58$. Misting fed by reverse osmosis at 70 % recovery, with 92 % of the spray evaporated in the air stream, gives $1/(0.70 \times 0.92) = 1.55$. Water use is given in liters per MWh of IT energy.

When the site is hot and humid, the wet bulb limits the pad. With an effectiveness of 0.85, the air leaving the pad stays above the ceiling whenever $T_{site} - 0.85\,(T_{site} - T_{wb}) > T_{ceil,ad}$, so a high wet bulb sets the boundary between sites where a pad suffices and sites where it does not.

### 2.6 Air side and electrical loads

The air-side load is $(1-\phi_{liq})$ of the IT power, with $\phi_{liq}$ = 0.93, 0.95 and 0.96 for A, B and C (a Vera Rubin product guide gives about 96 % liquid at the rack [@Lenovo2026a]), plus the heat gained through a container envelope in the sun. It is removed by a direct-expansion unit whose efficiency falls with the outdoor temperature. Fan power scales with $\rho\,\omega^3$ from 20 kW per MW of heat at full speed, and pumps take 10 kW per MW of IT. These loads are reported for Phases 2 and 3 of the project and do not enter the metrics of Section 4.

## 3. Weather

### 3.1 Sites

We study 30 data center hubs, chosen to cover the main markets and climates. Each hub is one point, usually in the area where data centers cluster (for example Ashburn, Virginia, or Saint-Denis near Paris). Four more sites, chosen for the third phase of the project (heat reuse), are run with the same method and listed apart in Table 2: Stockholm, the South Holland greenhouse belt, Chicago and Olkaria / Naivasha in Kenya. They enter no statistic over the hubs, and Sections 6.3, 6.6 and 6.9 give their results apart. In the text, Dubai, Johor and Cheyenne stand for the hubs of Dubai / Abu Dhabi, Johor Bahru and Cheyenne / Denver. The list, with coordinates and the weather station used, is in Table 2.

{{table2}}

### 3.2 Hourly reanalysis

For every site, we use hourly ERA5-Land from 2000 to 2025 at the grid cell of the point (about 9 km) [@MunozSabater2021; @C3S2025]: 2 m temperature and dew point, surface pressure, solar radiation and wind. Two sites on a coast, Singapore and Chicago, fall in cells with no land data; we move them to the nearest cell that is at least 85 % land (8.9 and 6.2 km away). The 29th of February is removed, so each year has 8,760 hours, and every hour gets its local time from the site's time zone.

### 3.3 Station correction

ERA5-Land smooths the hottest hours. For each site, we take the stations of NOAA's Integrated Surface Database [@Smith2011; @NOAA2026a] within 60 km whose record spans 2016 to 2024, and rank them by their distance in km plus one km per 10 m of height difference (by distance alone at Stockholm, the South Holland greenhouse belt, Chicago and Olkaria / Naivasha, which have no height in our list of sites). Of the three best, we keep the first that reports at least 70 % of the hours. If none does, we keep the one of the three that reports the most hours, provided it reaches 40 %, and flag it. Two stations were chosen by hand: Midway at Chicago, because the nearest station stands on the lake shore, and Washington Dulles at Ashburn, the second of the three, because the first, Leesburg, drifts against its neighbors (below). At Johannesburg, none of the three best reaches 70 %, and we use Pretoria-Irene ({{jnb_irene_km}} km, {{jnb_irene_dh}} m lower), with {{jnb_irene_cov}} % of the hours, and flag the site. A later check of all {{jnb_n_candidates}} candidates found {{jnb_n_ge70}} that reaches 70 %, Lanseria ({{jnb_lanseria_cov}} %), but it lies {{jnb_lanseria_km}} km away and {{jnb_lanseria_dh}} m lower than the site. The next, Baragwanath, reports {{jnb_baragwanath_cov}} % at {{jnb_baragwanath_km}} km. Olkaria in Kenya has no usable station: the only one within 60 km (Narok, {{olk_narok_km}} km) reports {{olk_narok_cov}} % of the hours. At the other {{st_n_other}} hubs, the station reports {{st_cov_min}} to {{st_cov_max}} % of the hours, at {{st_km_min}} to {{st_km_max}} km from the site. Each report with a valid dry bulb goes to its nearest full hour, within 30 minutes (a report at exactly half past goes to the even UTC hour), and each hour keeps the nearest of its reports, the first in the station's ISD file when two are equally near. Dry bulbs and dew points coded as suspect or erroneous by the quality control of the ISD (codes 2, 3, 6 and 7 [@NOAA2018isd]) are left out, as missing values, and those it flagged as suspect but then accepted (code A) are kept. Section 6.9 tests this filter.

The "station basis" maps the ERA5-Land dry bulb and dew point to the station, month by month, by empirical quantile mapping on 100 quantiles fitted over 2016 to 2024, and applies the mapping to all years from 2000. Of the {{n_res_stations}} stations, {{n_res_C}} report all or most hours in whole degrees Celsius and {{n_res_F}} in whole degrees Fahrenheit, so their quantiles come in steps, and a mapped series would pile up on whole degrees. Before the quantiles are taken, the reports tied at one value are therefore spread evenly across their rounding interval (1 °C, or 5/9 °C), with no random draw. At the Celsius stations, some of which also send reports in tenths, only the values on a whole degree are spread. The dew point is then capped at the dry bulb. We tested the method out of sample, fitting on 2016 to 2020 and scoring on 2021 to 2024 (Section 6.1).

A station's record can also shift, for example when its instrument or its site changes, and a shift inside the fit years biases the mapping. We compared each hub's station with the other stations among the three best of the selection above, and with the stations tested in Section 6.9, on the afternoon hours (12:00 to 16:00 local solar time) that both report: the mean difference of the dry bulb, year by year from 2016 to 2024. A difference that moves shows that one of the two stations moved, not which one; a move against two neighbors at once points to the hub's station. Of the 30 hubs, {{nb_n_hubs_checked}} have a neighbor with at least 1,500 common afternoon hours in 2016 to 2020 and in 2021 to 2024, and {{nb_n_hubs_two}} of them have two (at Montreal, one of the two is another station at the same airport); {{nb_hubs_none}} have none. Over the {{nb_n_pairs}} pairs, the yearly mean difference spans {{nb_range_median}} °C at the median, so a few tenths of a degree from year to year is common.

Two records need more. Leesburg, the first of the three stations at the Ashburn hub, drifts against both its neighbors: its yearly mean difference spans {{nb_lees_range_dulles}} °C against Washington Dulles and {{nb_lees_range_gaith}} °C against Gaithersburg, highest in {{nb_lees_year_hi}} and lowest in {{nb_lees_year_lo}} against both, while at every hub with two neighbors, the smaller of the two spans of the hub's station is at most {{nb_minrange_max}} °C. Dulles spans {{nb_dul_range_gaith}} °C against Gaithersburg, close to the median of the pairs, so the drift is Leesburg's, and we use Dulles. Fitted on 2016 to 2020 or on 2021 to 2024 only, its station basis gives {{rst_ash_fit1}} or {{rst_ash_fit2}} hours above the ceiling of B, each in its own P90 warm year, instead of {{rst_ash_base}}, and Leesburg gives {{rst_ash_alt}}, all in the same class of B with water. Seletar, the station of the Singapore hub, does not stand out in this check (the smaller of its two spans is {{nb_minrange_sg}} °C), but a separate comparison of the three Singapore stations finds a dated step in its record. On the afternoon hours of Singapore clock time (12:00 to 16:00) that all three stations report, it was {{sg_step_chg}} °C cooler relative to Changi in 2019 to 2024 than in January 2016 to August 2018, and {{sg_step_pl}} °C cooler relative to Paya Lebar, while Paya Lebar changed by only {{sg_step_plchg}} °C relative to Changi between the same periods. The change happens between September and December 2018, and it is Seletar's own. At Singapore, we therefore fit the mapping on 2019 to 2024 only. Where a hub has only one usable neighbor, the check cannot tell which station moved. Among these hubs, the largest span, {{nb_hyd_range}} °C, is Hyderabad's against Rajiv Gandhi, and Rajiv Gandhi itself and each half of the fit years give Hyderabad the same class. Section 6.9 repeats the fit-window test at every hub, and tests another nearby station at Singapore, Johannesburg, Hyderabad, Sydney, Ashburn and Frankfurt.

A quantile mapping cannot recover a single record hour, because it corrects the distribution and not the day. So we add an "observed basis": the station's own hourly dry bulb and dew point in the years when it reports at least 90 % of the hours (at Singapore from 2019 only, after the step in Seletar's record), with the missing hours, and the missing dew points, filled from the station basis, and the dew point again capped at the dry bulb. It covers fewer years (at most 2016 to 2024), so we use it to check the peak metrics, not to replace the station basis.

### 3.4 Global screen

To place the sites in a wider picture, we compute the dry metrics of archetypes A, B and C on a global grid of 0.25° from ERA5 [@Hersbach2020; @Carver2023], hour by hour from 2016 to 2025, for the cells that are at least half land between 60° S and 75° N. This screen is coarser than the site results. It reads the dry bulb only, takes the standard-atmosphere pressure at the cell height and the density of dry air, uses solar time and has no station correction. Fed with the same synthetic dry years, its hourly accumulators agree with the plant model within 1 %. It ignores the water vapor in the air. In the plant model, whose air-side film resistance scales with the mass flow of the air alone (Section 2.4), vapor raises the heat capacity rate of the air slightly but lowers the mass flow and, with it, the film coefficient, and the second weighs more. For archetype B, the model's ceiling in humid air therefore lies below the screen's dry-air ceiling, by {{vap_B_dT_w10}} °C at a humidity ratio of {{vap_w_lo_g}} g/kg and {{vap_B_dT_w25}} °C at {{vap_w_hi_g}} g/kg, so the screen counts very slightly fewer hours than the plant model there. The ten yearly values of each metric are reduced, cell by cell and metric by metric, to their median and their maximum, and land shares are weighted by the cosine of the latitude. Ten years are too few for a P90 warm year, so the screen has none. We compare it with the site results in Section 6.2.

### 3.5 Mid-century weather

Future weather is built from change factors taken quantile by quantile, as in quantile delta mapping, a method introduced for precipitation [@Cannon2015]. Here the factors are added to the hourly series of each site on the station basis (raw ERA5-Land at Olkaria) rather than used to correct a model. We take the daily maximum and minimum temperature and the daily mean relative humidity of five models of NASA's NEX-GDDP-CMIP6 [@Thrasher2022; @NASA2025] (GFDL-ESM4, IPSL-CM6A-LR, MPI-ESM1-2-HR, MRI-ESM2-0 and UKESM1-0-LL, one run each), under two shared socioeconomic pathways, SSP2-4.5 (intermediate emissions) and SSP5-8.5 (very high emissions), at the grid cell of each site. For each model, scenario and calendar month, pooled with the two months around it, the change of the daily maximum at percentile $p$ is the future quantile minus the baseline quantile, on 99 percentiles. The baseline is 2000 to 2025, the years of our weather (the historical run to 2014, then the scenario's own run), and the future is 2036 to 2055. Each day $d$ of the site's hourly series is shifted at its own percentile in its month: if its maximum $T_{max,d}$ and its minimum $T_{min,d}$ sit at the percentiles $p_{max}$ and $p_{min}$ of their month, every hour $h$ of the day becomes

$$T'_h = T_h + \Delta_{min}(p_{min}) + w_h\,\left[\Delta_{max}(p_{max}) - \Delta_{min}(p_{min})\right], \qquad w_h = \frac{T_h - T_{min,d}}{T_{max,d} - T_{min,d}}, \tag{7}$$

where $\Delta_{max}(p)$ and $\Delta_{min}(p)$ are the changes of the daily maximum and minimum at percentile $p$. The hottest hour thus moves by the change of the maximum, and the coldest by the change of the minimum. A day above the 99th or below the 1st percentile of its month takes the change at that percentile. When the shifted daily range would close (less than 0.5 °C), the whole day moves by the mean of the two changes. The relative humidity of each hour moves by the model's change of the mean relative humidity over the same three-month window, and the dew point follows. For the wetted pad only, a second case keeps the relative humidity of the base series; Section 6.6 compares the two.

This method keeps the sequence of days of the base series, so heat waves get hotter but not longer. It is meant as a screen for planning; design values need a local study.

Because each year keeps its days, a year under a given model and scenario is the same year made warmer. We therefore read every future series in today's P90 warm year of the site (Section 4.2), which pairs each future figure with today's. Under the change factors, the years can change rank, so these are the hours of today's P90 warm year under mid-century change, which is a different quantity from the P90 year of a future series. With each series picking its own P90 year instead, the year differs for {{fut245_n_repick_diff}} of the {{fut245_n_combos}} pairs of hub and model under SSP2-4.5 and {{fut585_n_repick_diff}} under SSP5-8.5. We also give the median of the yearly hours over the 26 years, which does not depend on the choice of a year. All changes are relative to 2000 to 2025.

## 4. Metrics and classes

### 4.1 Metrics

For each site, case and year, we compute:

- **AEH**, annual exceedance hours: hours with $f < 1$.
- **CDDH**, cooling-deficit degree-hours: the sum of $\max(0,\,T_{site} - T_{ceil})$ over the hours, in °C h.
- **$E_{def}$**, the heat left without a path to the air: the sum of $(1-f)\,Q_{des}$, in MWh per MW of IT.
- **PTDF**, the peak thermal deficit: the largest $1-f$ of the year, in % of the design liquid heat. The published yearly metrics also give its 99.9th percentile. $E_{def}$ and PTDF are metrics of the plant without a chiller (with its pre-cooler, when it has one): they measure the heat that the dry cooler alone cannot carry at the rack limit, that is, the IT heat that would have to be shed, or the load of a separate chiller serving racks of its own. A chiller that took over from the dry cooler in those hours would carry the whole heat, and a chiller in series after the dry cooler carries the share $g$ below.
- **Trim chiller.** A chiller in series after the dry cooler holds the facility supply at its full-load value while the racks keep their full heat, so the facility water returns to the dry cooler at $T_{lim} - \Delta T_{CDU} + \Delta T_{FWS}$, warmer than when load is shed. Since the dry cooler rejects heat in proportion to the difference between its fluid inlet and the air, it then carries more than $f$, and the chiller carries only the share

$$g = \mathrm{clip}\!\left(\frac{(1 - f_{unc})\,S}{S + \Delta T_{FWS} - \Delta T_{CDU}},\,0,\,1\right) \tag{8}$$

of the design liquid heat, where $f_{unc}$ is Eq. (4) before clipping, $\Delta T_{FWS}$ the temperature rise of the facility loop and $\Delta T_{CDU}$ the CDU approach, both at full load. For B with water at the rating point, $S$ = 11 °C, $\Delta T_{FWS}$ = 10 °C and $\Delta T_{CDU}$ = 4 °C, so the chiller carries 11/17 of what the dry cooler alone leaves. We report the peak of $g$ and its yearly energy.
- **CHP**, compound heat persistence: the longest run of consecutive days in which (a) at least 4 hours between 06:00 and 22:00 have $f < 0.9$, and (b) the spare capacity of the next night, the sum of $\max(0,\,f_{unc} - 1)\,Q_{des}$ from 22:00 to 06:00, is smaller than the deficit of the day. The night spare is the heat the chain could carry at the rack limit with its design flows. Condition (b) asks whether the night after a day could make up that day's deficit, for example by refilling a store emptied during the day. It describes persistence, and we do not model a store.
- **Water**, the water withdrawn by the pre-cooler, in L per MWh of IT.

For a year with pre-cooling, the same metrics are computed for the plant with its pre-cooler: the temperature of the air leaving the pre-cooler, $T_{pad,out} = T_{site} - \delta$ with $\delta$ of Eq. (5), takes the place of $T_{site}$, and the stack and the ceiling $T_{ceil,ad}$ of that plant (Section 2.5) take the place of $S$ and $T_{ceil}$. The spare of the next night in CHP is taken with the pre-cooler fully wetted.

### 4.2 Warm design year

For each site, we rank the 26 years by the CDDH of archetype B with water, without pre-cooling, and take the year closest to the 90th percentile as the "P90 warm year". The classes use that year. We also give the median year (closest to the median CDDH) and, for each metric, its largest value over the years. With 26 years, the 90th percentile falls halfway between the 23rd and the 24th year, so two years are equally close, and we take the warmer one. The median year is chosen the same way. Where the CDDH of the two years is also equal, as at sites with no deficit in any year, we take the earliest of the years with that CDDH. The year is then a tie-break, not a warm year, and Table 2 shows "–". With the cooler of the two years instead, the P90 year changes at {{tie_n_p90_diff}} of the 30 hubs, and the final class {{tie_class_diff_text}} (Section 7.1).

### 4.3 Classes

Each site gets one of five classes for a given design, on its P90 warm year:

- **I, dry only**: AEH ≤ 5 h and PTDF ≤ 5 % without pre-cooling.
- **II-A, dry with pre-cooling**: not I; with the pad, AEH ≤ 5 h and PTDF ≤ 5 %, water ≤ 150 L/MWh and baseline water stress below 40 %.
- **II-B, water conflict**: as II-A for heat, but water above 150 L/MWh or water stress of 40 % or more.
- **III-A, trim cooling**: not I or II; with the pad, AEH ≤ 250 h and CHP < 5 days.
- **III-B, chiller needed**: with the pad, AEH > 250 h or CHP ≥ 5 days.

The thresholds are an assumption of this study. Five hours a year is a tolerance, not a physical limit, and a reader can recompute the classes with other thresholds from the published yearly metrics. The water stress is the baseline water stress of WRI's Aqueduct 4.0 for the river basin of the site [@Kuzma2023; @WRI2023]. For Riyadh and Dubai, Aqueduct stores a flag (9999) instead of a ratio, because the supply is close to zero for at least six months of the year, and it places both in its highest category (above 80 %). We give them a stress of 100 %.

A site's final class is the stricter of its class on the station basis and its class on the observed basis. The two P90 years are not taken from the same number of years (26 and at most 9). The observed P90 year is chosen by the same rule on the station's own years (those with at least 90 % of the hours, from 2019 at Singapore; Section 3.3). At {{obs_p90_warmest_hubs}}, which have six such years or fewer, it is the one with the largest CDDH. {{no_obs_hubs}} have no such year, so their final class is their class on the station basis (Section 6.5). The observed class is therefore a check on the peak hours, which the mapping cannot recover, rather than a second estimate of the same quantity.

## 5. Sensitivity analysis

We use variance-based Sobol indices [@Sobol2001], estimated as in Saltelli et al. [@Saltelli2010] with the SALib library [@Herman2017], to rank the design inputs by their effect on AEH, $E_{def}$ and PTDF of the dry plant, on each site's P90 warm year (at {{p90_tiebreak_hubs}}, which have no deficit with B and water in any year, the tie-break year of Section 4.2, not a warm year). Eleven inputs vary over the ranges of Table 3: CDU approach (2.5 to 5 °C), dry-cooler approach (4 to 10 °C), recirculation (0.5 to 3.9 °C), design air rise (8 to 12 °C), air-side share (0.60 to 0.90), air-side exponent (0.50 to 0.65), tube velocity (0.6 to 1.5 m/s), propylene glycol (0 to 40 %), night fan-sound cut (0 to 10 dB), a site offset (0 to 1.5 °C) and the control margin (0.25 to 1.5 °C). The analysis is run on four sites of different climates (Paris, Madrid, Phoenix, Singapore), then pooled over the 30 hubs with the hub as one more input, which shows how much of the variance comes from the site and how much from the design. A third run adds the rack limit itself (40 to 50 °C). The per-site analysis is repeated with water in the loop and the glycol content left out (ten inputs), because glycol is sampled even at sites that never freeze (Section 6.7). We use {{sobol_n}} base samples and report SALib's bootstrap 95 % confidence intervals.

{{table3}}

## 6. Results

### 6.1 How good is the weather?

{{results_weather}}

### 6.2 Global screen

{{results_global}}

![The global screen for archetype B with water, dry, from ERA5 at 0.25° (dry bulb only, standard-atmosphere pressure, no station correction). (a) Median over 2016 to 2025 of the yearly hours above the ceiling. (b) Largest yearly peak thermal deficit of the ten years. Blank: sea, cells less than half land, and beyond 60° S and 75° N. Filled dots: the 30 hubs; open circles: the four heat-reuse sites (at this scale the markers of Amsterdam and the South Holland greenhouse belt, of Frankfurt, Zurich and Milan, and of Singapore and Johor Bahru overlap; the Amsterdam dot covers most of the South Holland circle). Axes in degrees of longitude and latitude.](../figures/out/fig2_global.pdf){width=100%}

### 6.3 The 30 hubs

{{results_hubs}}

![Exceedance hours by hub and case in each hub's P90 warm year (station basis; Olkaria / Naivasha on raw ERA5-Land). The 30 hubs are sorted by the hours of B, and the four heat-reuse sites follow below the horizontal line. Each column left of the vertical line changes one input from archetype B with water and no pre-cooling, whose column equals Table 2. A, C: archetype; DC 10 °C: catalog dry-cooler approach; layout: 3.5 °C recirculation; PG 35, EG 35: 35 % propylene or ethylene glycol; suburb, urban: urban offsets; night 5, night 10: night fan-sound cut in dB; realistic: water or PG 35 by hub. Right of the vertical line: hours still short with misting or a wetted pad (C pad: archetype C with a pad). The value is printed in each cell; white cells are zero, and the shading is linear up to 10 hours and logarithmic above. †: the P90 year has no deficit with B, so it is a tie-break (Section 4.2), and the other columns are read in that year too.](../figures/out/fig3_hub_cases.pdf){width=100%}

### 6.4 Anatomy of four heat waves

{{results_events}}

![Fourteen days around the hottest hour of 2016 to 2024 at four hubs (observed basis: the station's own hours, with gaps filled from the station basis; archetype B with water; local time). Top: site temperature, wet bulb and the dry ceiling. Bottom: share of the design liquid heat that the chain can reject, without and with a night fan-sound cut of 10 dB from 22:00 to 06:00 local time.](../figures/out/fig4_heat_events.pdf){width=100%}

### 6.5 Water and classes

{{results_water}}

![Water used by a wetted pad on archetype B with water in the loop, in the P90 warm year (station basis), against the baseline water stress of the hub's river basin (Aqueduct 4.0), for the 30 hubs. Rows are Aqueduct's categories, with the two flagged basins on their own row; markers in a row are spread vertically for legibility only. Water below 0.1 L/MWh, zero included, is drawn at 0.1. Marker: final class (stricter of the station and observed classes). Dashed lines: the class II-B thresholds.](../figures/out/fig5_water_classes.pdf){width=100%}

### 6.6 Mid-century

{{results_futures}}

![Hours above the ceiling of archetype B (water in the loop, no pre-cooling) in today's P90 warm year of each of the 30 hubs, on the station basis, sorted by today's hours. Open circle: today. Dot and diamond: the same calendar year with the change of 2036 to 2055 under SSP2-4.5 and SSP5-8.5, as the median of five models, with a bar from the lowest to the highest model; the spread of five models is not a confidence interval. The axis is log(1 + hours), so zero hours sit at the left edge.](../figures/out/fig6_futures.pdf){width=100%}

### 6.7 What matters most: site or design

{{results_sobol}}

### 6.8 Comparison with Jing (2026)

{{results_jing}}

### 6.9 How firm are the classes?

{{results_robustness}}

## 7. Discussion

{{discussion}}

### 7.1 Limitations

- **No manufacturer check off design.** The model is built on design ratings, so it matches them by construction. We found only one public manufacturer selection for a dry cooler [@Kelvion2023], which is not enough to test how the model scales with air density, fan speed or glycol. The counterflow relation of Eq. (1) is an approximation for a coil with several rows in cross-counterflow. It matches the rating at design by construction, and we have not quantified its error off design.
- **Assumed design inputs.** The air-side share of the coil resistance, its exponent, the misting effectiveness, the recirculation and the urban offsets are assumptions. Section 5 varies the air-side share, the exponent, the recirculation and a uniform site offset of 0 to 1.5 °C. The urban offsets are cases in Section 6.3, and the misting effectiveness is run at 0.5 and 0.8 in Section 6.5. The pad effectiveness of 0.85 lies in the upper part of the open data (Section 2.5); the four pads tested in a wind tunnel for greenhouse cooling reach less [@Franco2014], and with 0.70, {{rob_R_eps070_n}} hubs change class with the realistic coolant (Section 6.9).
- **Full load.** The plant runs at full IT power every hour, which overstates the hours with a deficit for a plant that runs below its rating.
- **Weather.** The station correction depends on one station per hub, at up to {{st_km_max}} km, and on the years used to fit it. Section 6.9 shows how far the hours of single hubs move with another station or half the years. At Johannesburg, the station and the reanalysis cell lie below the height that the project's list of sites gives the hub. The observed basis covers at most nine years, fills the hours its station misses (up to a tenth) from the station basis, and keeps the stations' reports as measured, in whole degrees at {{n_obsres_C}} of its stations (Celsius) and {{n_obsres_F}} (Fahrenheit). Spread across their rounding interval, with the tied hours ordered by the station basis, they would move the hours above the ceiling of B in the observed P90 warm year by up to {{obsspread_aehB_maxabs}} ({{obsspread_aehB_maxabs_hub}}), and at Singapore from {{obsspread_singapore_aeh_B_measured}} to {{obsspread_singapore_aeh_B_spread}}. At Dubai / Abu Dhabi, the pad would still fall short for {{obsspread_dubai_aeh_Bpad_spread:hours}}, with a peak deficit of {{obsspread_dubai_ptdf_Bpad_spread}} % instead of {{dubai_ptdfpadobs_p90}} %, so its class does not change. The quality filter of the station reports leaves out some high readings, such as London's {{isd_london_tmax_ks}} °C of 19 July 2022, and keeps some readings of 9 °C or less with no dew point on summer days at Paris and Marseille, such as {{isd_paris_cold_t}} °C two hours after {{isd_paris_cold_prev}} °C. With the reports coded suspect kept, Dubai / Abu Dhabi would be class III-A (Section 6.9). Joint hot and humid hours are not fully recovered by mapping the dry bulb and the dew point separately (Section 6.1).
- **Futures.** The change factors keep the observed sequence of days, use five models and apply one change of relative humidity per month to every hour. NEX-GDDP-CMIP6 is downscaled at 0.25°, coarser than the sites. The results are a screen, not design values.
- **Choice of the warm year.** Because two years always tie for the P90 warm year, the choice moves the figures of single hubs. With the cooler of the two years, the P90 year changes at {{tie_n_p90_diff}} hubs, the hours above the ceiling of B move by up to {{tie_aeh_maxabs_diff}} at {{tie_aeh_maxabs_hub}}, and their median over the 30 hubs is {{tie_aeh_median_cooler}} hours instead of {{aeh_B_p90_median_hubs}}. The final class changes {{tie_class_diff_text}}, but on the station basis alone, {{tie_station_class_text}} changes class. With archetype C, whose class is read on the station basis only (Section 6.5), {{tie_n_classC_diff}} hubs change class: {{tie_n_classC_into_I}} move into class I, and {{tie_classC_out_of_I}} leaves it ({{tie_n_classC_I_cooler}} in class I instead of {{n_classC_I}}). The yearly metrics of every year are published, so other choices can be recomputed.
- **Water stress.** Aqueduct gives a basin average for the present; it says nothing about the water rights of a given site.

## 8. Conclusions

{{conclusions}}

## Data and code

The code (Python 3.12), the configuration with the source of every design value, and the yearly metrics of every site, case and year are published with this preprint on GitHub and Zenodo. The code also rebuilds the hourly files of three weather years per site. {{data_statement}}

{{table5}}

## Author contributions and use of AI tools

{{ai_statement}}

## Conflicts of interest

The author received no funding for this work. The author works as an independent consultant for investors in modular data centers; no client funded or reviewed this work, and the author declares no other conflict of interest.

## References

{{references}}
