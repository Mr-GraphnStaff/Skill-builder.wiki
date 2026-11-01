"""Render readable PNG fallbacks from the Mermaid source blocks in wiki pages.

Requires matplotlib. Labels and relationships come from the Markdown; positions
are maintained here so the exported pictures stay readable without a web renderer.
Run from any directory with: python images/render_diagrams.py
"""
from pathlib import Path
import re
import textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'images'
BLUE = '#e8f1fb'
INK = '#16324f'

CONFIG = [
    ('Concepts-and-Folders.md', 0, 'work-and-sharing.png', 'Work folder and sharing repository are separate',
     {'O':(2,8.5),'W':(6,8.5),'P':(10,8.5),'S':(10,4.7),'L':(2,4.7),'R':(6,1.5)}),
    ('Settings-and-Repository-Setup.md', 0, 'project-root.png', 'How the Project Root field chooses work data',
     {'S':(2,8.5),'F':(2,5.2),'O':(6,8.5),'C':(6,5.2),'B':(10,8.5),'P':(10,5.2),'R':(3,1.5),'W':(9,1.5)}),
    ('Settings-and-Repository-Setup.md', 1, 'settings-and-sharing.png', 'Editing settings and sharing settings are separate',
     {'V':(2,9.1),'C':(10,9.1),'W':(6,6.8),'D':(2,4.6),'I':(10,6.8),'U':(6,2.8),'L':(10,0.9),'R':(2,0.9)}),
    ('Settings-and-Repository-Setup.md', 2, 'stable-and-preview.png', 'Stable and preview keep separate work data',
     {'B':(6,8.5),'S':(2.6,5.5),'P':(9.4,5.5),'SD':(2.6,2.2),'PD':(9.4,2.2)}),
    ('Repository-Layout.md', 0, 'submission-sequence.png', 'Submission uses a temporary isolated copy', None),
    ('Repository-Layout.md', 1, 'release-lifecycle.png', 'From editable draft to reviewed and merged version',
     {'D':(1.8,8),'C':(5.2,8),'P':(8.6,8),'U':(12,8),'R':(12,3.2),'A':(8.6,3.2),'M':(5.2,3.2),'B':(1.8,3.2)})
]

def wrap(text, width=22):
    return '\n'.join(textwrap.wrap(text, width=width, break_long_words=False))

def canvas(title, size=(12,8), limits=(14,11)):
    fig, ax = plt.subplots(figsize=size, dpi=140)
    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')
    ax.set_xlim(0, limits[0]); ax.set_ylim(0, limits[1]); ax.axis('off')
    fig.suptitle(title, fontsize=20, fontweight='bold', color=INK, y=.97)
    fig.subplots_adjust(left=.025, right=.975, bottom=.035, top=.91)
    return fig, ax

def box(ax, x, y, label, width=2.9, height=1.05, color=BLUE):
    patch = FancyBboxPatch((x-width/2,y-height/2),width,height,
                          boxstyle='round,pad=0.12',linewidth=1.5,
                          edgecolor=INK,facecolor=color,zorder=3)
    ax.add_patch(patch)
    ax.text(x,y,wrap(label),ha='center',va='center',fontsize=14,color=INK,zorder=4)
    return patch

def flow(block, title, positions):
    labels, edges = {}, []
    pattern = re.compile(r'(\w+)(?:\["([^"]+)"\])?\s*(-->|---)(?:\|"([^"]+)"\|)?\s*(\w+)(?:\["([^"]+)"\])?')
    for line in block.splitlines()[1:]:
        match = pattern.fullmatch(line.strip())
        if not match:
            raise ValueError('Unsupported Mermaid flow line: '+line)
        a, al, kind, caption, b, bl = match.groups()
        if al: labels[a]=al
        if bl: labels[b]=bl
        edges.append((a,b,kind,caption))
    assert set(labels)==set(positions), (labels,positions)
    fig, ax = canvas(title)
    patches={key:box(ax,*positions[key],label) for key,label in labels.items()}
    directions={(a,b) for a,b,_,_ in edges}
    for a,b,kind,caption in edges:
        x1,y1=positions[a]; x2,y2=positions[b]
        radius=.24 if (b,a) in directions else 0
        arrow=FancyArrowPatch((x1,y1),(x2,y2),patchA=patches[a],patchB=patches[b],
                              arrowstyle='-|>' if kind=='-->' else '-',
                              mutation_scale=19,linewidth=1.7,color='#416885',
                              connectionstyle=f'arc3,rad={radius}',zorder=2)
        ax.add_patch(arrow)
        if caption:
            dx,dy=x2-x1,y2-y1
            mx=(x1+x2)/2+radius*dy*.75
            my=(y1+y2)/2-radius*dx*.75+.25
            if abs(dy)<.01 and abs(dx)<=4.1:
                # Short horizontal gaps cannot fit multi-line captions between
                # boxes. Keep their labels above the entire row instead.
                my=(y1+y2)/2+1.15
            ax.text(mx,my,wrap(caption,26),ha='center',va='center',fontsize=11,color=INK,
                    bbox=dict(boxstyle='round,pad=.22',facecolor='white',edgecolor='none'),zorder=5)
    return fig

def sequence(block,title):
    participants=[]; events=[]
    for line in block.splitlines()[1:]:
        line=line.strip()
        participant=re.fullmatch(r'participant (\w+) as (.+)',line)
        arrow=re.fullmatch(r'(\w+)->>(\w+): (.+)',line)
        note=re.fullmatch(r'Note over (\w+): (.+)',line)
        if participant: participants.append(participant.groups())
        elif arrow: events.append(('arrow',*arrow.groups()))
        elif note: events.append(('note',*note.groups()))
        else: raise ValueError('Unsupported Mermaid sequence line: '+line)
    fig,ax=canvas(title,size=(14,11),limits=(18,13))
    positions={key:1.8+i*3.55 for i,(key,_) in enumerate(participants)}
    for key,label in participants:
        x=positions[key]
        box(ax,x,11.9,label,width=3.1,height=1.15)
        ax.plot([x,x],[.3,11.2],linestyle='--',color='#a9bac8',zorder=1)
    y=10.55
    for event in events:
        if event[0]=='arrow':
            _,a,b,label=event
            x1,x2=positions[a],positions[b]
            ax.add_patch(FancyArrowPatch((x1,y),(x2,y),arrowstyle='-|>',mutation_scale=18,
                                        linewidth=1.7,color=INK,zorder=2))
            ax.text((x1+x2)/2,y+.34,wrap(label,38),ha='center',va='bottom',fontsize=12,color=INK,
                    bbox=dict(facecolor='white',edgecolor='none',pad=2),zorder=4)
        else:
            _,a,label=event
            box(ax,positions[a],y+.1,label,width=3.1,height=.85,color='#fff3d3')
        y-=1.28
    return fig

for page,index,filename,title,positions in CONFIG:
    blocks=re.findall(r'```mermaid\s*\n(.*?)\n```',(ROOT/page).read_text(encoding='utf-8'),re.S)
    block=blocks[index]
    fig=flow(block,title,positions) if positions else sequence(block,title)
    target=OUT/filename
    fig.savefig(target,facecolor='white',bbox_inches='tight')
    plt.close(fig)
    print(filename)
