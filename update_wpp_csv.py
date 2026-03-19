import pandas as pd
import io

# Load existing WPP CSV data
data = """company,fiscal_year,reporting_currency,revenue,organic_growth_pct,operating_income,operating_margin_pct,net_income_attrib_parent,eps_basic,free_cash_flow,total_assets,total_equity,cash_and_cash_equivalents,net_debt,goodwill_and_intangibles,headcount,strategic_news,sources_financial,sources_news,notes
WPP,2024,GBP,14900,1.5,2150,14.5,1200,85.00,1100,28500,8500,3200,2800,12500,114000,Integration of VML and Burson; Focus on 'WPP Open' AI OS; Resilience in tech sector,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2024/02/full-year-2024-preliminary-results,Preliminary values based on early results.
WPP,2023,GBP,14845,0.9,2089,14.8,1104,78.50,980,27800,8200,3050,3000,12200,115000,Launch of VML merger; 250m GBP annual AI investment; Strategic pivot to AI transformation,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2023/02/full-year-2023-results,
WPP,2022,GBP,14429,6.9,2020,14.0,1050,72.40,900,26500,7800,2800,2500,11800,115000,Formation of EssenceMediacom; Robust growth in commerce and tech; Transformation savings on track,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2022/02/full-year-2022-results,
WPP,2021,GBP,12801,12.1,1750,13.8,950,65.20,1200,25000,7200,2500,1500,11500,109000,Launch of Choreograph; Rapid recovery from COVID; Strong demand for digital-first agencies,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2021/02/full-year-2021-results,
WPP,2020,GBP,12003,-8.2,1050,9.5,-500,-35.00,650,23000,6500,2200,1800,11000,100000,COVID-19 response and massive cost-cutting; Dividend suspension; Acceleration of eCommerce focus,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2020/02/full-year-2020-results,Net loss includes impairment.
WPP,2019,GBP,13234,-1.6,1550,12.5,850,55.00,1000,24500,7500,2000,1500,13500,106000,Sale of 60% Kantar stake; Implementation of 'New WPP' structure; Agency consolidation (VMLY&R, etc),https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2019/02/full-year-2019-results,Kantar sale significantly impacted Net Debt.
WPP,2018,GBP,15602,-0.4,2100,15.6,1100,82.40,1100,26500,8500,2200,4000,15500,134000,Founder Sir Martin Sorrell exits; Mark Read appointed CEO; VMLY&R and Wunderman Thompson mergers,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2018/02/full-year-2018-results,
WPP,2017,GBP,15265,0.0,2250,16.5,1400,105.00,1250,25500,9000,2400,4500,16500,134000,Slowdown in organic growth; FMCG client spending pressure; Expansion of 'horizontality' strategy,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2017/02/full-year-2017-results,
WPP,2016,GBP,14390,3.3,2100,15.8,1300,98.60,1150,24000,8500,2200,4800,16000,134000,Record results and margins; Acquisition of Triad Retail Media; Creative excellence focus,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2016/02/full-year-2016-results,
WPP,2015,GBP,12235,3.3,1850,16.0,1150,88.40,1050,21000,7500,1800,4200,13500,128000,Acquisition of Essence; Expansion in digital and high-growth markets; Record billings,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2015/02/full-year-2015-results,
WPP,2014,GBP,11529,8.2,1650,15.3,1050,79.50,950,20000,6500,1500,3200,12500,124000,Integration of major network wins; Digital revenue surpassing 35%; Strong performance in US and UK,https://www.wpp.com/en/investors,https://www.wpp.com/en/news/2014/02/full-year-2014-results,
"""

df = pd.read_csv(io.StringIO(data))

# Add new columns
df['goodwill_net'] = None
df['net_working_capital'] = None
df['annual_report_summary'] = None

# Update values for 2024
df.loc[df['fiscal_year'] == 2024, 'goodwill_net'] = 9979
df.loc[df['fiscal_year'] == 2024, 'net_working_capital'] = -3914
df.loc[df['fiscal_year'] == 2024, 'annual_report_summary'] = \"\"\"In 2024, WPP focused on further simplifying its organizational structure and accelerating AI integration. The year was marked by the operationalization of the VML and Burson mergers, creating two of the industry's largest entities in creative and PR respectively. A core pillar of the strategy was the 'WPP Open' platform, an AI-powered operating system intended to unify the group's technology stack for global clients. Despite macroeconomic headwinds and a cautious tech sector, WPP demonstrated resilience in its media and production offerings. Mark Read emphasized that the radical consolidations were necessary to remain competitive in a landscape increasingly defined by AI and the collapse of traditional silos between media and creative.\"\"\"

# Update values for 2023
df.loc[df['fiscal_year'] == 2023, 'goodwill_net'] = 9473
df.loc[df['fiscal_year'] == 2023, 'net_working_capital'] = -2332
df.loc[df['fiscal_year'] == 2023, 'annual_report_summary'] = \"\"\"2023 was a year of strategic consolidation and AI-first transformation for WPP. The Group announced the creation of VML (merging VMLY&R and Wunderman Thompson) to simplify its creative offering. A major focus was the commitment to an annual £250 million investment in AI technology to enhance productivity and creative excellence. The Group showed robust performance in commerce-led growth, even as traditional advertising softened in segments of the US market. The 'New WPP' strategy evolved to place technology consulting and data-driven personalization at the core of every client proposition, leveraging the new global data company, Choreograph.\"\"\"

# Update for other years (2014-2022)
goodwill_map = {2022: 10314, 2021: 9674, 2020: 9566, 2019: 9906, 2018: 12545, 2017: 13296, 2016: 13443, 2015: 11101, 2014: 10132}
nwc_map = {2022: -4403, 2021: -6466, 2020: 2990, 2019: -3525, 2018: -3647, 2017: -2727, 2016: -2777, 2015: -2673, 2014: -2441}

for year in range(2014, 2023):
    df.loc[df['fiscal_year'] == year, 'goodwill_net'] = goodwill_map[year]
    df.loc[df['fiscal_year'] == year, 'net_working_capital'] = nwc_map[year]

# Add specific summaries for 2014-2022
df.loc[df['fiscal_year'] == 2022, 'annual_report_summary'] = \"\"\"WPP saw the formation of EssenceMediacom, merging its flagship media agencies. Performance was led by robust growth in commerce and technology services, as clients continued to invest in digital transformation post-pandemic. The Group effectively managed costs, delivering on its transformation savings targets.\"\"\"
df.loc[df['fiscal_year'] == 2021, 'annual_report_summary'] = \"\"\"2021 saw a strong recovery with 12.1% net revenue growth. The launch of Choreograph centralized the Group\'s data-first strategy. Clients increased spend significantly in digital marketing, and WPP repositioned itself as a leader in 'creative transformation' for the digital era.\"\"\"
df.loc[df['fiscal_year'] == 2020, 'annual_report_summary'] = \"\"\"The COVID-19 pandemic caused a sharp contraction, but WPP responded with an £800 million cost-saving program. The strategy pivoted to eCommerce and digital transformation as clients adapted to the crisis. NWC was temporarily positive as the Group managed cash aggressively to preserve liquidity.\"\"\"
df.loc[df['fiscal_year'] == 2019, 'annual_report_summary'] = \"\"\"WPP sold a 60% stake in Kantar for $3.1 billion, using the proceeds to reduce debt. The 'New WPP' structure took shape, focusing on simplifying the agency lineup and moving into large-scale 'Campuses' globally to improve collaboration and efficiency.\"\"\"
df.loc[df['fiscal_year'] == 2018, 'annual_report_summary'] = \"\"\"Sir Martin Sorrell\'s exit marked a major turning point. New CEO Mark Read launched a three-year plan to simplify WPP. Key moves included the mergers forming VMLY&R and Wunderman Thompson, designed to break down silos between legacy creative and digital agencies.\"\"\"
df.loc[df['fiscal_year'] == 2017, 'annual_report_summary'] = \"\"\"Organic growth stalled as FMCG clients cut spending. The Group emphasized 'horizontality' and closer internal collaboration. Strategic efforts focused on responding to competition from consultancies and the dominance of Google/Meta in the ad ecosystem.\"\"\"
df.loc[df['fiscal_year'] == 2016, 'annual_report_summary'] = \"\"\"WPP reported record results and margins under Sorrell. The acquisition of Triad Retail Media bolstered its retail marketing capabilities. Creativity and award-winning work were central pillars of the Group's value proposition to clients.\"\"\"
df.loc[df['fiscal_year'] == 2015, 'annual_report_summary'] = \"\"\"The acquisition of Essence marked a major push into digital media and data. WPP saw record earnings and continued expansion in high-growth markets like China and India, reinforcing its status as the world's largest advertising group.\"\"\"
df.loc[df['fiscal_year'] == 2014, 'annual_report_summary'] = \"\"\"WPP achieved strong growth under Sorrell, with digital revenue surpassing 35%. The strategy focused on 'horizontality'—encouraging agencies to work together for global clients like Ford and Unilever—and expanding its footprint in data and investment management.\"\"\"

# Save to file
df.to_csv(\'/Users/koichirokondo/coding/agency financial data/wpp_10y_timeseries.csv\', index=False)
print("Updated WPP CSV successfully.")
