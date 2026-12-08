from pathlib import Path
import pandas as pd,plotly.graph_objects as go
from plotly.subplots import make_subplots
p=Path(__file__).parent;d=pd.read_csv(p/'macro.csv');latest=d.iloc[-1]
f=make_subplots(rows=2,cols=2,specs=[[{'type':'indicator'},{'type':'indicator'}],[{'type':'xy'},{'type':'xy'}]],row_heights=[.25,.75],subplot_titles=['','','Crecimiento del PBI real','Inflación al cierre'])
f.add_trace(go.Indicator(mode='number',value=latest.pbi_real_pct,number={'suffix':'%'},title={'text':f'PBI {int(latest.anio)}'}),1,1)
f.add_trace(go.Indicator(mode='number',value=latest.inflacion_fin_pct,number={'suffix':'%'},title={'text':f'Inflación {int(latest.anio)}'}),1,2)
f.add_trace(go.Bar(x=d.anio,y=d.pbi_real_pct,name='PBI real'),2,1);f.add_trace(go.Scatter(x=d.anio,y=d.inflacion_fin_pct,mode='lines+markers',name='Inflación'),2,2)
f.update_xaxes(dtick=1);f.update_yaxes(title_text='%');f.update_layout(title='Perú | Pulso macroeconómico 2021–2025',template='plotly_white',height=680,showlegend=False,annotations=list(f.layout.annotations)+[dict(text='Fuente: FMI, Artículo IV 2026 · datos históricos · inflación fin de periodo',xref='paper',yref='paper',x=0,y=-.15,showarrow=False)])
f.write_html(p/'dashboard.html',include_plotlyjs='cdn')
