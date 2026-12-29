%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%         This file is part of the edition www.nun-singet-und-seid-froh.info            %
% This file as well as the music or data represented in it is within the public domain. %
%      If you think that this file violates your copyright or other rights of you,      %
%               please contact us at mail@nun-singet-und-seid-froh.info                 %
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% based on templates/SSAATTBB/[SATB][SATB]/mensural/voices.ily
%

% \ficta benutzen (und anschließend eine Note mit Versetzungszeichen), um Versetzungszeichen über der Note zu setzen
% Damit werden 
ficta = { \once \set suggestAccidentals = ##t \once \override AccidentalSuggestion.avoid-slur = #'outside }

global = {
  \key f \major
  \time 3/2
  \partial 2
  \dynamicUp
  \autoBeamOff
  \hide Staff.BarLine
  %use
  %\once \undo \hide Staff.BarLine \bar"|" to create a bar that spans the systems
}

% the incipites

sopIincipit = {
  \clef "mensural-c1"
  \key f \major
  \time 3/2
  r1 r1 a'1 bes'1. a'2
}

altIincipit = {
  \clef "mensural-c3"
  \key f \major
  \time 3/2
  r1 r1 f1 bes1. c'2
}

sopIIincipit = {
  \clef "mensural-c1"
  \key f \major
  \time 3/2
  r1 r1 f'1 f'\breve
}

% tertius tenor
altIIincipit = {
  \clef "mensural-c4"
  \key f \major
  \time 3/2
  r1 r1 c1 d1. c2
}

% secundus altus:
basIIincipit = {
  \clef "mensural-c3"
  \key f \major
  \time 3/2
  r\longa r\longa r1 r1 c'1
}

tenIincipit = {
  \clef "mensural-c4"
  \key f \major
  \time 3/2
  r\longa r\longa r1 r1 c'1
}

tenIIincipit = {
  \clef "mensural-c4"
  \key f \major
  \time 3/2
  r\longa r\longa r1 r1 g1
}

basIincipit = {
  \clef "mensural-f"
  \key f \major
  \time 3/2
  r\longa r\longa r1 r1 c1
}

% articulation, dynamics, fermata and breathing marks
sopIArt = {

}

sopIIArt = \sopIArt

altIArt = \sopIArt

altIIArt = \sopIArt

tenIArt = \sopIArt

tenIIArt = \sopIArt

basIArt = \sopIArt

basIIArt = \sopIArt



% the tunes
sopIVoice = <<
  \sopIArt
  \relative c' {
    %{00%} a'2 |
    %{01%} bes2.( a4) bes2 |
    %{02%} c( d2.) d4 |
    %{03%} g,\breve.
    %{04%} |
    %{05%} R1.*4 |

    %{09%} c1 f,2 |
    %{10%} c'1 d2 |
    %{11%} d2.( c8[ bes] c2) | % TODO: anhören und prüfen, ob hier musica ficta mit cis b cis sinnvoll ist.
    %{12%} d1 a2 |
    %{13%} c1 d2 |
    %{14%} c2.( bes8[ a] bes4 c |
    %{15%} bes2 a) c |
    %{16%} c1 c2 |
    %{17%} c1 f,2 |
    %{18%} c'1 d2 |
    %{19%} d2.( c8[ bes] c2) | % Textverteilung nicht ganz wie in der Quelle angedeutet, damit im folgenden "gremio" das  nächste lange Melisma erhält.
    %{20%} d1 a2 |
    %{21%} c1 d2 |
    %{22%} c2.( bes8[ a] bes4 c |
    %{23%} \[ bes2 a) \] c |
    %{24%} c1. |
    %{25%} d1 d2 |
    %{26%} g, g g |
    %{27%} d'4( c bes c d2) |
    %{28%} g,2 c c |
    %{29%} c a4( g a bes |
    %{30%} c2) \[ bes( g) \] |
    %{31%} a1
  }
>>

sopIIVoice = <<
  \sopIIArt
  \relative c' {
    %{00%} f2 |
    %{01%} f1 f2 |
    %{02%} a1 bes2 |
    %{03%} c2.( \ficta b8[ a] \ficta b!2 | % b statt bes aus der quelle, weil es der Leitton zum Phrasen Ende ist.
    %{04%} c1.) |
    %{05%} R1.*4 |
    
    %{09%} a1 bes2 |
    %{10%} a g1 |
    %{11%} a1. |
    %{12%} a1 f2 |
    %{13%} g1 g2 |
    %{14%} a1 g2 |
    %{15%} f1( g2 |
    %{16%} a1) a2 |
    %{17%} a1 bes2 |
    %{18%} a g1 |
    %{19%} a1. |
    %{20%} a1 f2 |
    %{21%} g1 g2 |
    %{22%} a1 g2 |
    %{23%} f1( g2 |
    %{24%} a1.) |
    %{25%} bes1 bes2 |
    %{26%} c1 c2 |
    %{27%} f1. |
    %{28%} e1 e2 |
    %{29%} f2.( e8[ d] c4 d |
    %{30%} e4 c d2) c |
    %{31%} c1
  }
>>

altIVoice = <<
  \altIArt
  \relative c {
    %{00%} f2 |
    %{01%} bes2.( c4) d2 |
    %{02%} e f2.( e8[ d] |
    %{03%} e2) d1( |
    %{04%} c1.) |
    %{05%} R1.*4 |
    
    %{09%} c1 bes2 |
    %{10%} c4( d e c) g'2 |
    %{11%} f2( e1) |
    %{12%} c1. |
    %{13%} R1.*3 |
    
    %{16%} r1 c2 |
    %{17%} c1 bes2 |
    %{18%} c4( d e c) g'2 | % Textverteilung als die auf das Metrum des Cantus Firmus …
    %{19%} f( e1) |           % … auch weil diese beiden Noten in der quelle geschwärzt sind, was vermuten lässt.
    %{20%} d1. |
    %{21%} R1.*4 |

    %{25%} d2. d4 d2 |
    %{26%} c2.( bes4 g a |
    %{27%} bes c d e f d |
    %{28%} e d e f g2) |
    %{29%} f c f |
    %{30%} \[ e( d) \] g, |
    %{31%} c1
  }
>>

% Stimme "tertius tenor", in der Quelle im Altus Stimmbuch notiert.
altIIVoice = <<
  \altIIArt
  \relative c' {
    %{00%} c2 |
    %{01%} d2.( c4) bes2 |
    %{02%} a d1 |
    %{03%} c2( g1 |
    %{04%} c1.) |
    %{05%} R1.*4 |
    
    %{09%} f,1 d2 |
    %{10%} f( g2.) d4 |
    %{11%} f2( a1) |
    %{12%} a d2 |
    %{13%} c1 bes2 |
    %{14%} a2.( g8[ f] g4 a |
    %{15%} bes c d2) c |
    %{16%} f,1 f2 |
    %{17%} f1 d2 |
    %{18%} f g2.( d4) | % aus gründen der Singbarkeit wurde die Konsonantenhäufung zwischen "als die" nicht vor die viertelnote gelegt.
    %{19%} f2( a1) | % So(nne) auf diese beiden Noten, da sie in der Quelle schwarz eingefärbt sind und so mit den anderen Stimmen homophon.
    %{20%} a1 d2 |
    %{21%} c1 bes2 |
    %{22%} a2.( g8[ f] g4 a |
    %{23%} bes c d2) c |
    %{24%} f,1. |
    %{25%} bes1 bes2 |
    %{26%} g1 c2 |
    %{27%} d2.( c4 bes a |
    %{28%} g1.) |
    %{29%} f1 f2 |
    %{30%} g4( a bes2) c |
    %{31%} a1
  }
>>



% Stimme "secundus altus", in der Quelle im Stimmbuch Bassus notiert.
basIIVoice = <<
  \basIIArt
  \relative c' {
    %{00%} r2 |
    %{01%} R1.*3 |

    %{04%} r1 c2 |
    %{05%} d2.( e4 f2.
    %{06%}  g4 a2) f |
    %{07%} e d1 |
    %{08%} e1. |
    %{09%} f1 f2 |
    %{10%} \[ f( e) \] d1
    %{11%}  a' |
    %{12%} f f2 |
    %{13%} e1 d2 |
    %{14%} e2.( f4 d c |
    %{15%} d e f2) e |
    %{16%} f1 f2 |
    %{17%} f1 f2 |
    %{18%} \[ f( e) \] d1
    %{19%}  a' |
    %{20%} f f2 |
    %{21%} e1 d2 |
    %{22%} e2.( f4 d c |
    %{23%} d e f2) e |
    %{24%} f1. |
    %{25%} f1 g2 |
    %{26%} e4( d e f g c, |
    %{27%} f1) d2 |
    %{28%} g2.( f4 e d |
    %{29%} c2) f f |
    %{30%} g1 e2 |
    %{31%} d1
  }
>>

tenIVoice = <<
  \tenIArt
  \relative c' {
    %{00%} r2 |
    %{01%} R1.*3 |

    %{04%} r1 c2 |
    %{05%} f,1 f2 |
    %{06%} a1 bes2 |
    %{07%} \once \slurDown c2.( \ficta b8[ a] \ficta b!2 | % b statt bes, weil es der Leitton zum Phrasenende ist.
    %{08%} c1.) |
    %{09%} c1 d2 |
    %{10%} c1 bes2 |
    %{11%} a1. |
    %{12%} a |
    %{13%} R1.*3 |
    
    %{16%} r1 a2 |
    %{17%} c1 d2 |
    %{18%} c1 bes2 |
    %{19%} a1. |
    %{20%} a1. |
    %{21%} R1.*4 |
    
    %{25%} d,1 d2 |
    %{26%} e1 e2 |
    %{27%} \[ f1.( |
    %{28%} c'1.) \] |
    %{29%} a1 a2 |
    %{30%} g1 g2 |
    %{31%} f1
  }
>>

tenIIVoice = <<
  \tenIIArt
  \relative c' {
    %{00%} r2 |
    %{01%} R1.*3 |

    %{04%} r1 g2 |
    %{05%} bes1. | % hier 3/2, weil sich so am ehesten der Rest der Phrase auf 3er Takte ausgleichen lässt und Schröter auch an anderen Stellen (z.B. im Cantus Firmus bei Wonne und Sonne) auf die Punktierung einer 3er Brevis verzichtet.
    %{06%} a2.( bes4 c2) |
    %{07%} f, g1 |
    %{08%} g1. |
    %{09%} a2.( g4) f( g) |
    %{10%} a2( e) g |
    %{11%} d( e1) |
    %{12%} f1. |
    %{13%} R1.*3

    %{16%} r1 c'2 |
    %{17%} a2.( g4 f g |
    %{18%} a2) e g |
    %{19%} d e1 |
    %{20%} f1. |
    %{21%} R1.*4 |

    %{25%} \[ f2( d) \] g |
    %{26%} g1 g2 |
    %{27%} d1 r2 |
    %{28%} c1 c2 |
    %{30%} c1 c2 |
    %{29%} e g c, |
    %{31%} c1
  }
>>

basIVoice = <<
  \basIArt
  \relative c {
    %{00%} r2 |
    %{01%} R1.*3 |

    %{04%} r1 c2 |
    %{05%} bes2.( c4 d e) |
    %{06%} f1 d2 |
    %{07%} c g1( |
    %{08%} c1.) |
    %{09%} f,1 bes2 |
    %{10%} \[ f( c') \] g |
    %{11%} d'( a1) |
    %{12%} d1. |
    %{13%} R1.*3

    %{16%} r1 f,2 |
    %{17%} f1 bes2 |
    %{18%} \[ f( c') \] g |
    %{19%} d'( a1) |
    %{20%} d1. |
    %{21%} R1.*4 |
    
    %{25%} bes1 g2 |
    %{26%} c1 c2 |
    %{27%} \[ bes1.( |
    %{28%} c1.) \] |
    %{29%} f,1 f2 |
    %{30%} \[ c'2( g) \] c |
    %{31%} f,1
  }
>>
