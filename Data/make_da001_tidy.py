"""Tidy CSV for Tong, Camesano & Johnson (2005b) DA001 in quartz, read from N.W.'s workbook
(Tong2005b_DA001_IHOP_rules1234_rs_x2_vs_HYDEQ.xlsx -- the original .xls files were not in the project; values rounded to 4-5 dp).
Same reading as N.W.'s ds.py setup('t05')."""
import sys, csv, openpyxl
wb=openpyxl.load_workbook(sys.argv[1],data_only=True); sm=wb['Summary']; INFO={}
for r in range(4,30):
    c=sm.cell(r,1).value
    if c and any(s.endswith(f'{c} Curves') for s in wb.sheetnames): INFO[c]=dict(IS=sm.cell(r,2).value,vel=sm.cell(r,3).value,C0=sm.cell(r,4).value)
H=['source','medium','colloid_um','velocity_mday','IS_mM','chemistry','condition_id','curve','x','x_type','value','C0_per_mL','column_role','workbook_tab','workbook_col']
w=csv.writer(open(sys.argv[2],'w',newline='')); w.writerow(H); n=0
for k,inf in INFO.items():
    sh=[s for s in wb.sheetnames if s.endswith(f'{k} Curves')][0]; ws=wb[sh]
    for r in range(6,ws.max_row+1):
        for cx,cy,cur,xt,sc in ((1,2,'BTEC','PV',1.0),(5,6,'RP','m',0.01)):
            a,b=ws.cell(r,cx).value,ws.cell(r,cy).value
            if isinstance(a,(int,float)) and isinstance(b,(int,float)):
                w.writerow(['Tong2005b','quartz',0.83,float(inf['vel']),float(inf['IS']),'unfavorable',f'DA001_{k}',cur,a*sc,xt,b,float(inf['C0']),'primary',sh,k]); n+=1
print(n,'rows',len(INFO),'columns')
