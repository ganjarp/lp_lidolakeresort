import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = r"c:\laragon\www\lp-lidoresort\report_assets"

def gen_logo():
    fig, ax = plt.subplots(figsize=(3, 3))
    ax.axis('off')
    
    # Yellow outer circle / seal
    c_out = patches.Circle((1.5, 1.5), 1.35, fc='#facc15', ec='#ca8a04', lw=3)
    ax.add_patch(c_out)
    
    # Inner border
    c_in = patches.Circle((1.5, 1.5), 1.2, fc='none', ec='#854d0e', lw=1.5, ls='--')
    ax.add_patch(c_in)
    
    # Shield / Mountain green
    mountain = patches.Polygon([[1.5, 2.3], [2.2, 1.0], [0.8, 1.0]], fc='#15803d', ec='#14532d', lw=2)
    ax.add_patch(mountain)
    
    # Golden flame / symbol
    flame = patches.Polygon([[1.5, 2.1], [1.7, 1.4], [1.5, 1.6], [1.3, 1.4]], fc='#fef08a', ec='#ca8a04', lw=1.2)
    ax.add_patch(flame)
    
    # Ribbon at bottom
    ribbon = patches.FancyBboxPatch((0.6, 0.45), 1.8, 0.35, boxstyle="round,pad=0.08", fc='#15803d', ec='#14532d', lw=1.5)
    ax.add_patch(ribbon)
    ax.text(1.5, 0.62, "PAKUAN", ha='center', va='center', color='white', fontweight='bold', fontsize=8)
    
    # Text around
    ax.text(1.5, 2.55, "UNIVERSITAS", ha='center', va='center', color='#713f12', fontweight='bold', fontsize=8)
    
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 3)
    filepath = os.path.join(OUTPUT_DIR, "logo_unpak.png")
    fig.savefig(filepath, dpi=200, bbox_inches='tight', facecolor='none')
    plt.close(fig)
    print("Saved logo_unpak.png")

if __name__ == '__main__':
    gen_logo()
