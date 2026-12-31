%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%         This file is part of the edition www.nun-singet-und-seid-froh.info            %
% This file as well as the music or data represented in it is within the public domain. %
%      If you think that this file violates your copyright or other rights of you,      %
%               please contact us at mail@nun-singet-und-seid-froh.info                 %
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% this is based on templates/SAM/SAM/modern/voices.ily

% common settings of all voices
global = {
  \key f \major
  \time 2/2
  \partial 2
  \autoBeamOff
  \set melismaBusyProperties = #'(melismaBusy slurMelismaBusy)
}

cueTie = {
  \override NoteHead.font-size = #-3
  \override NoteHead.layer = #-1
  \override Stem.font-size = #-3
  \override Flag.font-size = #-3
}

% articulation, dynamics, fermata and breathing marks
sopArt = { }

altArt = { }

menArt = { }


% the tunes
sopVoice = <<
  \sopArt
  \relative c''
  {
    %{00%}    g2 |
    %{01%}    g2 a |
    %{02%}    bes4( a) g2 |
    %{03%}    a2.( g4) |
    %{04%}    f2 \breathe f |
    %{05%}    g4.( f8 e4) f8([  g]) |
    %{06%}    a2 a |
    %{07%}    d,1( |
    %{08%}    d2) \breathe g|
    %{09%}    g2 a |
    %{10%}    bes4( a) g2 |
    %{11%}    a2.( g4) |
    %{12%}    f2 f |
    %{13%}    g4.( f8 e4) f8([ g]) |
    %{14%}    a2 a |
    %{15%}    d,1( |
    %{16%}    d2.) \breathe d'4 |
    %{17%}    c4 bes bes a |
    %{18%}    bes2 a \breathe |
    %{19%}    bes2. c4 |
    %{20%}    d4 bes c2 |
    %{21%}    a4 \breathe a bes2 |
    %{22%}    a2 g4 g |
    %{23%}    a2 f4 \breathe e |
    %{24%}    d g g fis |
    %{25%}    g2 \bar "|."
  }
>>

altVoice = <<
  \altArt
  \relative c'
  {
    %{00%} d2 |
    %{01%} es2. d4 |
    %{02%} g4 f2 es4 |
    %{03%} d4 \breathe d bes'2( |
    %{04%} a4 bes8[ c] bes4 c8[ d] |
    %{05%} c2~ c8[ bes a g] |
    %{06%} f4)  e!8([ d]) e4 e |
    %{07%} d4.( c8 bes4 a4 |
    %{08%} bes2) \breathe d2 |
    %{09%} es2. d4 |
    %{10%} g4 f2 es4 |
    %{11%} d4 \breathe d bes'2( |
    %{12%} a4 bes8[ c] bes4 c8[ d] |
    %{13%} c2~ c8[ bes a g] |
    %{14%} f4) e!8([ d]) e4 e |
    %{15%} d4.( c8 bes4 a4 |
    %{16%} bes2.) \breathe f'8([ g]) |
    %{17%} as4 bes!4 g4 f8([ es]) |
    %{18%} <<f2 \new Voice { \voiceTwo { d2 } }>> \breathe <<c2 \new Voice { \voiceTwo { c2} } >> |
    %{19%} f4 d g e! |
    %{20%} a!4.( g8[ f8 e16[ d16] e4) |
    %{21%} f2 r4 d |
    %{22%} f4.( e8 d4) c |
    %{23%} d8 c b!4 a2 \breathe |
    %{24%} bes!4 a8 g a4 a |
    %{25%} <<d2 \new Voice { \voiceTwo { b!2 } }>>
  }
>>

menVoice = <<
  \menArt
  \relative c
  {
    %{00%} r2 |
    %{01%} R1 |
    %{02%} R1 |
    %{03%} r4 d d es |
    %{04%} f2 d |
    %{05%} es4.( d8) c4 \breathe bes |
    %{06%} d2. c4
    %{07%} d2 d |
    <<
      { \voiceOne g,1 }
      \new Voice { \voiceTwo \cueTie \parenthesize \relative c' { g1 } }
    %{08%} >> \oneVoice |
    %{09%} R1 |
    %{10%} R1 |
    %{11%} r4 d' d es |
    %{12%} f2 d |
    %{13%} es4.( d8) c4 \breathe bes |
    %{14%} d2. c4 |
    %{15%} d2 d |
    <<
      { \voiceOne g,2. }
      \new Voice { \voiceTwo \cueTie \parenthesize \relative c' { g2. } }
    %{16%} >> \breathe \oneVoice bes'4 |
    %{17%} f8[( es]) d4 es f |
    %{18%} bes,4 \breathe bes f'4.( es8 |
    %{19%} d8) d g4.( f8) e!4 |
    %{20%} f4 g c,2 |
    %{21%} f2 r2 |
    %{22%} r4 f f e |
    %{23%} d8 a e'4 d2 \breathe |
    %{24%} g4 g8 g d4 d |
    <<
      { \voiceOne g,2 }
      \new Voice { \voiceTwo \cueTie \parenthesize \relative c' { g2 } }
    %{25%} >> \oneVoice
  }
>>
