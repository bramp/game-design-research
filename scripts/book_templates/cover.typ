// Standalone 7" x 10" editorial series cover template (full-bleed)
// Invoked with --input keys via sys.inputs:
//   series, volume_label, category_badge, coverage, title, subtitle,
//   author, imprint, accent, accent_light, cover_bg, art_path

#let series_name   = sys.inputs.at("series", default: "Video Game Design Research")
#let volume_label  = sys.inputs.at("volume_label", default: "VOLUME I")
#let cat_badge     = sys.inputs.at("category_badge", default: "GENRE DESIGN MONOGRAPH")
#let coverage      = sys.inputs.at("coverage", default: "1976–2026")
#let book_title    = sys.inputs.at("title", default: "Research Monograph")
#let book_subtitle = sys.inputs.at("subtitle", default: "")
#let author_name   = sys.inputs.at("author", default: "Andrew Brampton")
#let imprint_name  = sys.inputs.at("imprint", default: "bramp.net")
#let accent        = rgb(sys.inputs.at("accent", default: "#b85d00"))
#let accent_light  = rgb(sys.inputs.at("accent_light", default: "#f59e0b"))
#let cover_bg      = rgb(sys.inputs.at("cover_bg", default: "#111722"))
#let art_path      = sys.inputs.at("art_path", default: "")

#let tlen = book_title.len()
#let title_size = if tlen > 82 { 19pt } else if tlen > 68 { 20.5pt } else if tlen > 52 { 22.5pt } else { 25.5pt }

#set page(width: 7in, height: 10in, margin: 0pt, fill: cover_bg)
#set text(font: "Source Serif 4", fill: rgb("#f3f1ec"))

// Top accent ribbon
#place(top + left, rect(width: 7in, height: 10pt, fill: accent, stroke: none))

// Subtle outer hair-rule editorial frame
#place(
  top + left,
  dx: 0.42in,
  dy: 0.42in,
  rect(width: 6.16in, height: 9.16in, fill: none, stroke: 0.5pt + rgb(255, 255, 255, 32)),
)

#pad(left: 0.62in, right: 0.62in, top: 0.60in, bottom: 0.58in)[
  #block(width: 100%, height: 100%)[
    // Series masthead row
    #grid(
      columns: (1fr, auto),
      align: (left + horizon, right + horizon),
      text(
        font: "Space Grotesk",
        size: 8.2pt,
        weight: "bold",
        tracking: 1.8pt,
        fill: rgb("#d5dce6"),
      )[#upper(series_name)],
      text(
        font: "JetBrains Mono",
        size: 7.8pt,
        weight: "bold",
        tracking: 1.1pt,
        fill: accent_light,
      )[#upper(volume_label) · #coverage],
    )

    #v(7pt)
    #line(length: 100%, stroke: 0.75pt + accent_light)
    #v(14pt)

    // Framed fine-art cover plate (3:4 ratio centered cleanly)
    #align(center)[
      #box(
        width: 4.05in,
        height: 5.40in,
        stroke: 1.2pt + accent_light,
        inset: 4pt,
        fill: rgb("#0a0e14"),
        if art_path != "" {
          image(art_path, width: 100%, height: 100%, fit: "cover")
        } else {
          rect(width: 100%, height: 100%, fill: accent.darken(65%))
        },
      )
    ]

    #v(1fr)

    // Category pill
    #box(
      fill: accent,
      radius: 2pt,
      inset: (x: 7pt, y: 3.5pt),
      text(
        font: "JetBrains Mono",
        size: 6.7pt,
        weight: "bold",
        tracking: 1.1pt,
        fill: rgb("#ffffff"),
      )[#upper(cat_badge)],
    )

    #v(9pt)

    // Book Title
    #par(leading: 0.50em, justify: false)[
      #text(
        font: "Space Grotesk",
        size: title_size,
        weight: "bold",
        fill: rgb("#f8fafc"),
        hyphenate: false,
      )[#book_title]
    ]

    #v(7pt)

    // Subtitle
    #if book_subtitle != "" [
      #par(leading: 0.55em, justify: false)[
        #text(
          font: "Source Serif 4",
          size: 9.8pt,
          style: "italic",
          fill: rgb("#cbd5e1"),
        )[#book_subtitle]
      ]
      #v(10pt)
    ]

    // Bottom divider & author/imprint row
    #line(length: 100%, stroke: 1.4pt + accent)
    #v(8pt)
    #grid(
      columns: (1fr, auto),
      align: (left + horizon, right + horizon),
      text(
        font: "Space Grotesk",
        size: 9.5pt,
        weight: "medium",
        tracking: 1.4pt,
        fill: rgb("#f3f1ec"),
      )[#upper(author_name)],
      text(
        font: "JetBrains Mono",
        size: 8.2pt,
        weight: "bold",
        tracking: 0.9pt,
        fill: accent_light,
      )[#upper(imprint_name)],
    )
  ]
]
