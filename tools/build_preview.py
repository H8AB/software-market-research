#!/usr/bin/env python3
"""Build a versioned, explicitly partial preview from the report's actual chart functions."""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/software-market-research/scripts'))
import research
from report_html import REPORT_VERSION
from report_dynamics import trajectory_chart, contribution_bridge
from report_diagrams import text


def build():
    data=research.load(ROOT/'examples/uptime-scan.json')
    econ,model=data['analysis']['economics'],data['dynamics']
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1630" viewBox="0 0 1200 1630" role="img" aria-labelledby="preview-title"><title id="preview-title">Software Market Research '+REPORT_VERSION+' — selected charts, not the full report</title><rect width="1200" height="1630" fill="#f3f6fb"/><g font-family="Arial, sans-serif">'
    svg+=text(44,48,'SOFTWARE MARKET RESEARCH',width=80,size=17,weight='600',color='#365a87')
    svg+=text(1150,48,'v'+REPORT_VERSION,width=25,size=17,weight='600',anchor='end')
    svg+=text(44,96,'Can the business grow within the team’s capacity?',width=100,size=29,weight='600',color='#193354')
    svg+=text(44,130,'SELECTED FIGURES · Illustrative assumptions, not forecasts · Download HTML for the complete report',width=140,size=13,color='#6c7e97')
    for y,chart,height,chart_height in [(160,trajectory_chart(econ,model,'hours'),480,395),(660,trajectory_chart(econ,model,'cumulative_balance'),480,395),(1160,contribution_bridge(econ),370,300)]:
        svg+=f'<rect x="30" y="{y}" width="1140" height="{height}" rx="14" fill="white" stroke="#d9e3ef"/>'
        chart=chart.replace('<svg ', f'<svg width="930" height="{chart_height}" ', 1)
        svg+=f'<g transform="translate(72 {y+12}) scale(1.13)">'+chart+'</g>'
    svg+=text(44,1572,'Read the full report: Releases → Assets → report.en.html or report.zh-CN.html',width=140,size=15,weight='600')
    svg+=text(44,1602,'github.com/H8AB/software-market-research · Public-source example · Publisher evidence and model assumptions are disclosed',width=150,size=12,color='#6c7e97')
    svg+='</g></svg>'
    target=ROOT/'examples/report-preview.svg'
    target.write_bytes(svg.encode('utf-8'))
    return target


if __name__=='__main__':
    print(build())
