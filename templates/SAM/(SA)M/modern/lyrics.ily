%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%         This file is part of the edition www.nun-singet-und-seid-froh.info            %
% This file as well as the music or data represented in it is within the public domain. %
%      If you think that this file violates your copyright or other rights of you,      %
%               please contact us at mail@nun-singet-und-seid-froh.info                 %
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% based on templates/SAM/two-systems/modern/lyrics.ily

\version "2.24.0"
commonLyrics = \lyricmode {
  \set stanza = "1. "
}

stanzas =
\markup {
  \fill-line {
    " "
    \column {
      \line {
        \bold "2. "
        \column {
          ""
        }
      }
    }
    " "
    \column {
      \line {
        \bold "3."
        \column {
          ""
        }
      }
    }
    " "
  }
}
