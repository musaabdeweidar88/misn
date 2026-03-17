import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(14, 10))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

# Colors
color_iv = '#4A90E2'
color_mod = '#F5A623'
color_dv = '#D0021B'
color_interv = '#7ED321'

# Boxes
def draw_box(ax, x, y, width, height, text, color, fontsize=14):
    rect = patches.Rectangle((x, y), width, height, linewidth=2, edgecolor='black', facecolor=color, alpha=0.3)
    ax.add_patch(rect)
    ax.text(x + width/2, y + height/2, text,
            horizontalalignment='center', verticalalignment='center',
            fontsize=fontsize, fontweight='bold', wrap=True)

# Draw IV
draw_box(ax, 1, 4.5, 2, 1, "Misinformation Shocks", color_iv)

# Draw DV
draw_box(ax, 7, 4.5, 2, 1, "Panic Buying", color_dv)

# Draw Interventions
draw_box(ax, 3.5, 6.5, 3, 2.5, "Intervention Strategies\n\n• Rational\n• Emotional\n• Corrective\n• Visual\n• Combined", color_interv)

# Draw Moderators (Consumer Segments)
draw_box(ax, 3.5, 1, 3, 1.5, "Consumer Segments\n\n(FOMO Level)", color_mod)

# Arrows and Hypotheses
def draw_arrow(ax, x1, y1, x2, y2, text, h_offset=0, v_offset=0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", lw=2, color='black'))
    ax.text((x1+x2)/2 + h_offset, (y1+y2)/2 + v_offset, text,
            horizontalalignment='center', verticalalignment='center',
            fontsize=14, fontweight='bold', color='darkblue')

# H1: IV -> DV (without intervention)
ax.annotate("", xy=(7, 5), xytext=(3, 5),
            arrowprops=dict(arrowstyle="->", lw=2, color='red', ls='--'))
ax.text(5, 4.7, "H1: Increased Panic Buying (No Intervention)",
        horizontalalignment='center', verticalalignment='center',
        fontsize=14, fontweight='bold', color='red')

# H2: Interventions -> IV/DV relationship (Moderation) or Interventions -> DV
# Let's draw arrow from Interventions to the line between IV and DV
ax.annotate("", xy=(5, 5), xytext=(5, 6.5),
            arrowprops=dict(arrowstyle="->", lw=2, color='green'))
ax.text(5.1, 5.75, "H2, H3, H4:\nStrategies Reduce Panic Buying",
        horizontalalignment='left', verticalalignment='center',
        fontsize=12, fontweight='bold', color='green')

# H5: Consumer Segments -> Interventions effect
ax.annotate("", xy=(5, 5), xytext=(5, 2.5),
            arrowprops=dict(arrowstyle="->", lw=2, color='orange'))
ax.text(5.1, 3.75, "H5: Differential Effect by FOMO Levels",
        horizontalalignment='left', verticalalignment='center',
        fontsize=12, fontweight='bold', color='darkorange')

# Title
plt.text(5, 9.5, "Conceptual Framework",
         horizontalalignment='center', verticalalignment='center',
         fontsize=20, fontweight='bold')

plt.tight_layout()
plt.savefig('framework_diagram.png', dpi=300, bbox_inches='tight')
print("Diagram saved to framework_diagram.png")
