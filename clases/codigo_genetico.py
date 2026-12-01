from itertools import product

import pandas as pd
import matplotlib.pyplot as plt
from plotnine import (
    aes,
    geom_point,
    geom_segment,
    geom_text,
    ggplot,
    labs,
    lims,
    scale_color_brewer,
    scale_y_reverse,
    theme,
    theme_void,
)

# Código genético estándar, con bases de ARN (U en lugar de T).
genetic_code = {
    "UUU": "Phe", "UUC": "Phe", "UUA": "Leu", "UUG": "Leu",
    "UCU": "Ser", "UCC": "Ser", "UCA": "Ser", "UCG": "Ser",
    "UAU": "Tyr", "UAC": "Tyr", "UAA": "Stop", "UAG": "Stop",
    "UGU": "Cys", "UGC": "Cys", "UGA": "Stop", "UGG": "Trp",
    "CUU": "Leu", "CUC": "Leu", "CUA": "Leu", "CUG": "Leu",
    "CCU": "Pro", "CCC": "Pro", "CCA": "Pro", "CCG": "Pro",
    "CAU": "His", "CAC": "His", "CAA": "Gln", "CAG": "Gln",
    "CGU": "Arg", "CGC": "Arg", "CGA": "Arg", "CGG": "Arg",
    "AUU": "Ile", "AUC": "Ile", "AUA": "Ile", "AUG": "Met",
    "ACU": "Thr", "ACC": "Thr", "ACA": "Thr", "ACG": "Thr",
    "AAU": "Asn", "AAC": "Asn", "AAA": "Lys", "AAG": "Lys",
    "AGU": "Ser", "AGC": "Ser", "AGA": "Arg", "AGG": "Arg",
    "GUU": "Val", "GUC": "Val", "GUA": "Val", "GUG": "Val",
    "GCU": "Ala", "GCC": "Ala", "GCA": "Ala", "GCG": "Ala",
    "GAU": "Asp", "GAC": "Asp", "GAA": "Glu", "GAG": "Glu",
    "GGU": "Gly", "GGC": "Gly", "GGA": "Gly", "GGG": "Gly",
}

# Ordenar los codones de forma predecible.
codons = ["".join(bases) for bases in product("UCAG", repeat=3)]

df = pd.DataFrame({
    "codon": codons,
    "amino_acid": [genetic_code[codon] for codon in codons],
})

# Asignar una posición vertical a cada codón y aminoácido.
amino_acids = sorted(df["amino_acid"].unique())
codon_y = {codon: i for i, codon in enumerate(codons)}
amino_acid_y = {aa: i for i, aa in enumerate(amino_acids)}

df["y_codon"] = df["codon"].map(codon_y)
df["y_amino_acid"] = df["amino_acid"].map(amino_acid_y)

plot = (
    ggplot(df)
    + geom_segment(
        aes(
            x=1,
            y="y_codon",
            xend=2,
            yend="y_amino_acid",
            color="amino_acid",
        ),
        alpha=0.45,
    )
    + geom_point(aes(x=1, y="y_codon", color="amino_acid"), size=2)
    + geom_point(aes(x=2, y="y_amino_acid", color="amino_acid"), size=2)
    + geom_text(
        aes(x=1, y="y_codon", label="codon"),
        ha="right",
        nudge_x=-0.05,
        size=8,
    )
    + geom_text(
        aes(x=2, y="y_amino_acid", label="amino_acid"),
        ha="left",
        nudge_x=0.05,
        size=9,
    )
    + lims(x=(0.65, 2.35))
    + scale_y_reverse()
    + scale_color_brewer(type="qual", palette="Set3")
    + labs(title="Código genético: codones y aminoácidos", color="Aminoácido")
    + theme_void()
    + theme(figure_size=(8, 12))
)

if __name__ == "__main__":
    # Guardar la gráfica en la misma carpeta que este script.
    plot.save("codigo_genetico.png", width=8, height=12, dpi=300)
    print("Gráfica guardada como codigo_genetico.png")

    # Abrir una ventana con la gráfica cuando el entorno lo permita.
    plt.show()
