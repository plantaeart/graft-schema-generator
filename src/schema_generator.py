#!/usr/bin/env python3
import argparse, hashlib, json, math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib.lines import Line2D
from PIL import Image

MARGIN=0.04

def load(path):
    data=json.loads(Path(path).read_text())
    for key in ("canvas","groups","nodes","edges"):
        if key not in data: raise ValueError(f"missing key: {key}")
    return data

def overlap(a,b,pad=0.0):
    return min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0])>pad and min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1])>pad

def point_in_box(p,b,pad=MARGIN):
    return b[0]+pad<p[0]<b[0]+b[2]-pad and b[1]+pad<p[1]<b[1]+b[3]-pad

def segment_hits_box(a,b,box):
    if point_in_box(a,box,0) or point_in_box(b,box,0): return False
    for i in range(1,100):
        t=i/100
        p=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
        if point_in_box(p,box): return True
    return False

def validate_geometry(s):
    nodes={n["id"]:(n["x"],n["y"],n["w"],n["h"]) for n in s["nodes"]}
    errors=[]
    ids=list(nodes)
    for i,a in enumerate(ids):
        for b in ids[i+1:]:
            if overlap(nodes[a],nodes[b]): errors.append({"type":"node_overlap","a":a,"b":b})
    for e in s["edges"]:
        pts=[tuple(p) for p in e["points"]]
        for j in range(len(pts)-1):
            for nid,box in nodes.items():
                if nid in (e.get("from"),e.get("to")): continue
                if segment_hits_box(pts[j],pts[j+1],box):
                    errors.append({"type":"edge_crosses_node","edge":e["id"],"node":nid})
        if "label_pos" in e:
            p=e["label_pos"]
            for nid,box in nodes.items():
                if point_in_box(p,box,0): errors.append({"type":"label_over_node","edge":e["id"],"node":nid})
    return errors

def render(schema_path,output):
    s=load(schema_path); out=Path(output); out.parent.mkdir(parents=True,exist_ok=True)
    c=s["canvas"]; w,h=c["width"],c["height"]
    fig,ax=plt.subplots(figsize=(w/100,h/100),dpi=100,facecolor="white")
    ax.set_facecolor("white"); ax.set_xlim(0,w); ax.set_ylim(0,h); ax.axis("off")
    for g in s["groups"]:
        ax.add_patch(Rectangle((g["x"],g["y"]),g["w"],g["h"],facecolor=g["fill"],edgecolor=g["stroke"],lw=2,zorder=0))
        ax.text(g["x"]+g["w"]/2,g["y"]+g["h"]-18,g["title"],ha="center",va="top",fontsize=12,weight="bold",color="#172033",zorder=5)
    node_map={}
    for n in s["nodes"]:
        node_map[n["id"]]=n
        ax.add_patch(FancyBboxPatch((n["x"],n["y"]),n["w"],n["h"],boxstyle="round,pad=0.02,rounding_size=5",facecolor=n["fill"],edgecolor=n["stroke"],lw=1.7,zorder=3))
        color=n.get("text","#172033")
        ax.text(n["x"]+n["w"]/2,n["y"]+n["h"]-15,n["title"],ha="center",va="top",fontsize=8.8,weight="bold",color=color,zorder=5)
        if n.get("lines"):
            ax.text(n["x"]+n["w"]/2,n["y"]+n["h"]-40,"\n".join(n["lines"]),ha="center",va="top",fontsize=6.8,linespacing=1.25,color=color,zorder=5)
    for e in s["edges"]:
        pts=[tuple(p) for p in e["points"]]
        color=e.get("color","#53657a")
        # Draw every routed edge as one continuous polyline. Rounded joins avoid
        # visible gaps at orthogonal corners and remain deterministic.
        line=Line2D(
            [p[0] for p in pts], [p[1] for p in pts],
            color=color, linewidth=1.35, solid_capstyle="round",
            solid_joinstyle="round", zorder=2
        )
        ax.add_line(line)
        # Overlay only the terminal arrowhead. The short transparent shaft
        # overlaps the continuous line, so no break appears before the head.
        ax.add_patch(FancyArrowPatch(
            pts[-2], pts[-1], arrowstyle="-|>", mutation_scale=10,
            linewidth=1.35, color=color, shrinkA=0, shrinkB=0, zorder=2.2
        ))
        if e.get("label"):
            x,y=e["label_pos"]
            ax.text(x,y,e["label"],ha="center",va="center",fontsize=6.8,weight="bold",color=e.get("color","#334155"),bbox=dict(boxstyle="round,pad=.15",facecolor="white",edgecolor="#cbd5e1",lw=.6),zorder=6)
    ax.text(w/2,26,s.get("title","Schema"),ha="center",fontsize=16,weight="bold",color="#172033")
    ax.text(w/2,10,s.get("subtitle",""),ha="center",fontsize=9,color="#64748b")
    plt.savefig(out.with_suffix(".png"),facecolor="white",bbox_inches=None,pad_inches=0)
    plt.savefig(out.with_suffix(".svg"),facecolor="white",bbox_inches=None,pad_inches=0,metadata={"Date":None})
    plt.close(fig)
    im=Image.open(out.with_suffix(".png"))
    errors=validate_geometry(s)
    opaque=im.mode=="RGB" or (im.mode=="RGBA" and im.getextrema()[3]==(255,255))
    report={"status":"PASS" if not errors and opaque else "FAIL","dimensions":list(im.size),"opaque":opaque,"errors":errors}
    out.with_suffix(".quality.json").write_text(json.dumps(report,indent=2)+"\n")
    return report

def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd",required=True)
    for name in ("render","validate"):
        q=sub.add_parser(name); q.add_argument("schema"); q.add_argument("--output",required=True)
    a=p.parse_args(); report=render(a.schema,a.output)
    print(json.dumps(report,indent=2))
    if a.cmd=="validate" and report["status"]!="PASS": raise SystemExit(1)
if __name__=="__main__": main()
