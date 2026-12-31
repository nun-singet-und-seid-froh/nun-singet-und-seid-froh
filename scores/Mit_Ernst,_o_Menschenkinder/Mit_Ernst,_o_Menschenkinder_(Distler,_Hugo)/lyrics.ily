%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%         This file is part of the edition www.nun-singet-und-seid-froh.info            %
% This file as well as the music or data represented in it is within the public domain. %
%      If you think that this file violates your copyright or other rights of you,      %
%               please contact us at mail@nun-singet-und-seid-froh.info                 %
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% based on templates/SAM/SAM/modern/lyrics.ily

sopLyrics = \lyricmode {
  \set stanza = "1. "
  %{00%} Mit
  %{01%} Ernst, o
  %{02%} Men -- schen --
  %{03%} kin --
  %{04%} der, das
  %{05%} Herz __ in__
  %{06%} euch be --
  %{07%} stellt, __
  %{08%} da --
  %{09%} mit das
  %{10%} Heil der
  %{11%} Sün --
  %{12%} der, der
  %{13%} gro -- ße
  %{14%} Wun -- der --
  %{15%} held, __
  %{16%} den
  %{17%} Gott aus Gnad'" "al --
  %{18%} lein der
  %{19%} Welt zum
  %{20%} Licht und Le --
  %{21%} ben ge -- sen --
  %{22%} det und ge --
  %{23%} ge -- ben, bei
  %{24%} euch auch keh -- re
  %{25%} ein!
}

altLyrics = \lyricmode {
  \set stanza = "1. "
  %{00%} Mit
  %{01%} Ernst, o
  %{02%} Men -- schen -- kin --
  %{03%} der, das Herz __
  %{06%} in euch be --
  %{07%} stellt, __
  %{08%} da --
  %{09%} mit das
  %{10%} Heil der Sün --
  %{11%} der, der gro --
  %{14%} ße Wun -- der
  %{15%} held, __
  %{16%} den
  %{17%} Gott aus "Gnad'" al --
  %{18%} lein der
  %{19%} Welt zum Licht und
  %{20%} Le --
  %{21%} ben ge --
  %{22%} sen -- det
  %{23%} und ge -- ge -- ben,
  %{24%} bei euch auch keh -- re
  %{25%} ein!
}

menLyrics = \lyricmode {
  \set stanza = "1. "
  %{03%} Mit Ernst, o
  %{04%} Men -- schen --
  %{05%} kin -- der, das
  %{06%} Herz in
  %{07%} euch be --
  %{08%} stellt,
  %{11%} da -- mit das
  %{12%} Heil der
  %{13%} Sün -- der, der
  %{14%} gro -- ße
  %{15%} Wun -- der --
  %{16%} held, den
  %{17%} Gott aus Gnad' al --
  %{18%} lein der Welt, __
  %{19%} der Welt __ zum
  %{20%} Licht und Le --
  %{21%} ben
  %{22%} ge -- sen -- det
  %{23%} und ge -- ge -- ben,
  %{24%} bei euch auch keh -- re
  %{25%} ein!
}

stanzas =
\markup {
  \magnify #1.2 {
    \fill-line {
      \center-column {
        \line {
          \column {
            \line {
              \column { "2. " }
              \column {
                "Bereitet doch fein tüchtig"
                "den Weg dem großen Gast;"
                "macht seine Steige richtig,"
                "laßt alles, was er haßt;"
                "macht alle Bahnen recht,"
                "die Täler all’ erhöhet,"
                "macht niedrig, was hoch stehet,"
                "was krumm ist, gleich und schlecht."
                \null
              }
            }
          }
          \column {
            \line {
              \column {
                \hspace #5
              }
            }
          }
          \column {
            \line {
              \column { "3. " }
              \column {
                "Ein Herz, das Demut liebet,"
                "bei Gott am höchsten steht;"
                "ein Herz, das Hochmut übet,"
                "mit Angst zugrunde geht;"
                "ein Herz, das richtig ist"
                "und folget Gottes Leiten,"
                "das kann sich recht bereiten,"
                "zu dem kommt Jesus Christ."
                \null
              }
            }
          }
        }
        \line {
          \column { "4. " }
          \column {
            "Ach mache du mich Armen"
            "in dieser heilgen Zeit"
            "aus Güte und Erbarmen,"
            "Herr Jesu, selbst bereit!"
            "Zeuch in mein Herz hinein"
            "vom Stall und von der Krippen,"
            "so werden Herz und Lippen"
            "dir allzeit dankbar sein."
            \null
          }
        }
      }
    }
  }
}
