%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%         This file is part of the edition www.nun-singet-und-seid-froh.info            %
% This file as well as the music or data represented in it is within the public domain. %
%      If you think that this file violates your copyright or other rights of you,      %
%               please contact us at mail@nun-singet-und-seid-froh.info                 %
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% based on templates/SSATB/SSATB/mensural/voices.ily

global = \transpose c g, {
  \key c \major
  \time 3/2
  \autoBeamOff
}

sopIncipit = {
  \clef "mensural-g"
  \key c \major
  \time 3/2
  \relative c'' { r\breve c2. }
}

altIncipit = {
  \clef "mensural-g"
  \key c \major
  \time 3/2
  \relative c'' { r\breve g2. }
}

tenIIncipit = {
  \clef "mensural-c2"
  \key c \major
  \time 3/2
  \relative c' { r\breve e2. }
}

tenIIIncipit = {
  \clef "mensural-c3"
  \key c \major
  \time 3/2
  \relative c' { c2. }
}

basIncipit = {
  \clef "mensural-c4"
  \key c \major
  \time 3/2
  \relative c' { r\breve c2. }
}

% articulation, dynamics, fermata and breathing marks
commonArt = {
  %{01%} s1. |
  %{02%} s1. |
  %{03%} s1. |
  %{04%} s1. |
  %{05%} \time 4/2 s\breve |
  %{06%} s\breve |
  %{07%} s\breve |
  %{08%} s\breve |
  %{09%} s\breve |
  %{10%} \time 3/2 s1. |
  %{11%} s1. |
  %{12%} s1. |
  %{13%} s1. |
  %{14%} \time 4/2 s\breve |
  %{15%} s\breve |
  %{16%} s\breve |
  %{17%} s\breve |
  %{18%} s\breve |
  %{19%} s\breve |
  %{20%} s\breve |
  %{21%} s\breve |
  %{22%} s\breve |
  %{23%} \time 3/2 s1. |
  %{24%} s1. |
  %{25%} s1. |
  %{26%} s1. |
  %{27%} \time 4/2 s\breve |
  %{28%} s\breve |
  %{29%} s\breve |
  %{30%} s\breve |
  %{31%} s\breve |
  %{32%} \time 3/2 s1. |
  %{33%} s1. |
  %{34%} s1. |
  %{35%} s1. |
  %{36%} s1. |
  %{37%} s1. |
  %{38%} s1. |
  %{39%} s1. |
  %{40%} s1. |
  %{41%} s1. |
  %{42%} s1. |
  %{43%} s1. |
  %{44%} s1. |
  %{45%} \time 4/2 s\breve |
  %{46%} s\breve |
  %{47%} \time 2/2 s1 |
  %{48%} \time 3/2 s1. |
  %{49%} s1. |
  %{50%} s1. |
  %{51%} s1. |
  %{52%} s1. |
  %{53%} s1. |
  %{54%} s1. |
  %{55%} \time 4/2 s\breve |
  %{56%} s\breve |
  %{57%} s\breve |
  %{58%} s\breve |
  %{59%} s\breve |
  %{60%} s\breve |
  %{61%} s\breve |
  %{62%} s\breve |
  %{63%} s\breve |
  %{64%} s\breve |
  %{65%} s\breve |
  %{66%} s\breve |
  %{67%} s\breve |
  %{68%} s\breve |
  %{69%} s\breve |
  %{70%} s\breve |
  %{71%} s\breve |
  %{72%} s\breve |
  %{73%} s\breve |
  %{74%} s\breve |
  %{75%} s\breve |
  %{76%} s\breve |
  %{77%} s\breve |
  %{78%} \time 3/2 s1. |
  %{79%} s1. |
  %{80%} \time 4/2 s\breve \once \undo \hide Staff.BarLine \bar "|." |
}

sopArt = \commonArt

altArt = \commonArt

tenIArt = \commonArt

tenIIArt = \commonArt

basArt = \commonArt

sopVoice = \transpose c g, <<
  \sopArt
  \relative c''
  {
    %{01%} R1. |
    %{02%} R1. |
    %{03%} c2. d4 e2 |
    %{04%} g2. f4 e2 |
    %{05%} \time 4/2 f\breve |
    %{06%} e1 r2 c8([ d e f] |
    %{07%} g4. f8 e4) e d1 |
    %{08%} r2 d4 g2 fis4 g4 d |
    %{09%} c a b b a d b2 |
    %{10%} \time 3/2 R1. |
    %{11%} R1. |
    %{12%} g'2. f4 e2 |
    %{13%} c2. d4 e2 |
    %{14%} \time 4/2 r4 e g2 f4 d f f |
    %{15%} e2 r4 e c2 a4 a |
    %{16%} d d b2 r1 |
    %{17%} r4 g g'2 e4 c e e |
    %{18%} d4 b c2 e4 f e fis |
    %{19%} g2 r r4 d g8([ f e d] |
    %{20%} c4) d e2 r4 g g8([ f e d] |
    %{21%} c4) d e g g4 fis g2 |
    %{22%} r4 d g8([ f e d] c4) d g,2 |
    %{23%} \time 3/2 R1. |
    %{24%} R1. |
    %{25%} c2. d4 e2 |
    %{26%} g2. f4 e2 |
    %{27%} \time 4/2 c1 g2 g |
    %{28%} a8([ g a b] c[ b c a] b4) c c b |
    %{29%} c1 r2 g' |
    %{30%} c, c r2 g'4.( f8 |
    %{31%} e[ d e f] g[ f g e] fis4) g g fis |
    %{32%} \time 3/2 g1 c,2 |
    %{33%} d2. c4 d2 |
    %{34%} e1 fis2 |
    %{35%} g1. |
    %{36%} r2 r c, |
    %{37%} d2. c4 d2 |
    %{38%} c1 d2 |
    %{39%} e1. |
    %{40%} r2 r a, |
    %{41%} b2. a4 b2 |
    %{42%} c1 d2 |
    %{43%} e1 e2 |
    %{44%} f1 g2 |
    %{45%} \time 4/2 a4 a f e d a' f e |
    %{46%} d a' f d c g' e d |
    %{47%} \time 2/2 s1*0 c4 e d2 |
    %{48%} \time 3/2 R1. |
    %{49%} R1. |
    %{50%} g2. f4 e2 |
    %{51%} c2. d4 e2 |
    %{52%} c2 c b |
    %{53%} c1 c2 |
    %{54%} e2 g d |
    %{55%} \time 4/2 e2 e4 e d2 e |
    %{56%} r1 g4( f e f |
    %{57%} g f e d c2) c |
    %{58%} c1 e2 e |
    %{59%} e1 f4 g a g |
    %{60%} f2 e r1 |
    %{61%} r1 f4 g a g |
    %{62%} f( e d2. cis8[ b] cis2) |
    %{63%} d\breve |
    %{64%} r1 b4( a g a |
    %{65%} b4 a b c d2) e |
    %{66%} d e2. f4 g f |
    %{67%} e2 c4( b8[ a] g1) |
    %{68%} r1 e'4 f g f |
    %{69%} e2 d4 g e fis g2 |
    %{70%} r2 r4 e d c a b |
    %{71%} c4.( b16[ a] b4) d b c d g |
    %{72%} g f d e f2 r4 e |
    %{73%} f d cis2 r r4 e |
    %{74%} f4 d e c b2 r |
    %{75%} r4 c a b c2 r4 g' |
    %{76%} g e f d c c a b |
    %{77%} c2 r4 g' g e g e |
    %{78%} \time 3/2 s1*0 c2 r4 g' a f |
    %{79%} g e c2 r4 f |
    %{80%} \time 4/2 e\longa*1/2
  }
>>

altVoice = \transpose c g, <<
  \altArt
  \relative c''
  {
    %{01%} R1. |
    %{02%} R1. |
    %{03%} g2. g4 c2 |
    %{04%} b2. a4 c2 |
    %{05%} \time 4/2 c\breve |
    %{06%} c2 c8([ d e f] g4. f8 e4. d8 |
    %{07%} c4) c c2.( b8[ a] b4) b |
    %{08%} a d b2 r d4 g ~ |
    %{09%} g fis g d d4 a g2 |
    %{10%} \time 3/2 R1. |
    %{11%} R1. |
    %{12%} c2. a4 c2 |
    %{13%} c2. b4 c2 |
    %{14%} \time 4/2 r4 c e2 d4 a d d |
    %{15%} b b c2 a4 a c c |
    %{16%} b2 r4 b c2 a4 c |
    %{17%} d d g,2 r4 g c c |
    %{18%} b d e2 c4 a c c |
    %{19%} b2 r r4 g' e8([ d c b] |
    %{20%} a4) b c e f d c2 |
    %{21%} e4 g8([ f] e[ d] e2) d4 b b |
    %{22%} c a b g' f f e2 |
    %{23%} \time 3/2 R1. |
    %{24%} R1. |
    %{25%} g,2. g4 c2 |
    %{26%} b2. a4 c2 |
    %{27%} \time 4/2 g1 e2 e |
    %{28%} r1 r2 g |
    %{29%} e e4 c' g2 g |
    %{30%} a8([ g a b] c[ b c a] b4) c c b |
    %{31%} c c c g d'4 cis d d |
    %{32%} \time 3/2 b2.( a4 g2) |
    %{33%} r1 r2 |
    %{34%} r2 r c |
    %{35%} d2. c4 d2 |
    %{36%} e1 fis2 |
    %{37%} g1. |
    %{38%} r2 r a, |
    %{39%} b2. a4 b2 |
    %{40%} c1 d2 |
    %{41%} e1 e2 |
    %{42%} e1 f2 |
    %{43%} a1 r2 |
    %{44%} a,2 a d |
    %{45%} \time 4/2 cis2 r4 a' f e d a' |
    %{46%} f e d g e d c g' |
    %{47%} \time 2/2 s1*0 e4 c b2 |
    %{48%} \time 3/2 R1. |
    %{49%} R1. |
    %{50%} c2. a4 c2 |
    %{51%} c2. b4 c2 |
    %{52%} e2 g d |
    %{53%} e1 e2 |
    %{54%} c2 c b |
    %{55%} \time 4/2 c2 c r g |
    %{56%} a g c c |
    %{57%} c1 g'4( f e f |
    %{58%} g f e d c2) c |
    %{59%} c c2. b4 a e' |
    %{60%} a,2 a f'4 g a g |
    %{61%} f2 e r2 f4 g |
    %{62%} a g f( d e1) |
    %{63%} a, b4( a g a |
    %{64%} b4 a b c d2) d |
    %{65%} d1 r2 g, ~ |
    %{66%} g g g1 |
    %{67%} r2 e'2. f4 g f |
    %{68%} e2 d r c ~ |
    %{69%} c b r2 r4 e |
    %{70%} c d e2 r r4 d |
    %{71%} g4 f d b d c b2 |
    %{72%} r r4 c a b c2 |
    %{73%} r2 r4 e e d b cis |
    %{74%} d2 r r4 g g f |
    %{75%} d e c d g4 e f d |
    %{76%} c2 r4 g' g e f d |
    %{77%} c c c b c2 r4 g' |
    %{78%} \time 3/2 s1*0 a4 f g e c2 |
    %{79%} r4 g' a f f c |
    %{80%} \time 4/2 c\longa*1/2
  }
>>

tenIVoice = \transpose c g, <<
  \tenIArt
  \relative c'
  {
    %{01%} R1. |
    %{02%} R1. |
    %{03%} e2. d4 c2 |
    %{04%} d2. d4 g2 |
    %{05%} \time 4/2 a\breve |
    %{06%} g2 r c,8([ d e f] g4. f8 |
    %{07%} e4. d8 c4) c d2 d4 g ~ |
    %{08%} g fis g d' c a b2 |
    %{09%} r2 d,4 g2 fis4 g2 |
    %{10%} \time 3/2 R1. |
    %{11%} R1. |
    %{12%} e2. f4 g2 |
    %{13%} a2. f4 g2 |
    %{14%} \time 4/2 r1 r4 f a2 |
    %{15%} g4 e g g f( e8[ d] c2) |
    %{16%} r4 d g2 e4 c e e |
    %{17%} d1 r4 e g2 ~ |
    %{18%} g g4 g a2. a4 |
    %{19%} d,2 r4 e a g g c, |
    %{20%} f d c2 r4 g' e8([ d c b] |
    %{21%} a4) b c c c' a g4.( f8 |
    %{22%} e4) a, e'8([ d c b] a4) b c2 |
    %{23%} \time 3/2 R1. |
    %{24%} R1. |
    %{25%} e2. d4 c2 |
    %{26%} d2. d4 g2 |
    %{27%} \time 4/2 R\breve |
    %{28%} r2 c, g g |
    %{29%} a8([ g a b] c[ b c a] b4) c c b |
    %{30%} c c c c g' fis g g |
    %{31%} g g c, c' a g a a |
    %{32%} \time 3/2 g1 e2 |
    %{33%} g2. a4 g2 |
    %{34%} g1 a2 |
    %{35%} d,1 g2 |
    %{36%} g2. g4 a2 |
    %{37%} d,1 g2 |
    %{38%} e1 a2 |
    %{39%} gis2. fis4 gis2 |
    %{40%} a1 f2 |
    %{41%} e1 e2 |
    %{42%} a,2. a4 a'2 |
    %{43%} a1 a2 |
    %{44%} f1( e4 d |
    %{45%} \time 4/2 e2) r4 a a4 a a2 |
    %{46%} a a4 g g2 g |
    %{47%} \time 2/2 s1*0 g4 g g2 |
    %{48%} \time 3/2 R1. |
    %{49%} R1. |
    %{50%} e2. f4 g2 |
    %{51%} a2. f4 g2 |
    %{52%} g2 g g |
    %{53%} g1 g2 |
    %{54%} g2 g g |
    %{55%} \time 4/2 g2 g r2 r4 e |
    %{56%} d2 e g g |
    %{57%} g1 e4( d c d |
    %{58%} e d e f g2) a |
    %{59%} g a2. b4 c cis |
    %{60%} d2( c4 b a2) a |
    %{61%} a4 b c b a2 a |
    %{62%} a2. a4 a a a2 |
    %{63%} fis1 g ~ |
    %{64%} g2 d g1 ~ |
    %{65%} g b4( a g a |
    %{66%} b a g f e2) e |
    %{67%} g1 r1 |
    %{68%} g4 a b a g2 g |
    %{69%} r2 r4 b a a g g |
    %{70%} f f e2 r r4 g |
    %{71%} g a g g d g g b |
    %{72%} c a bes g f2 r4 c'|
    %{73%} c4 b a a a fis g e |
    %{74%} d2 r4 c d b c a |
    %{75%} g g' f f e g a g |
    %{76%} e2 r4 d g c, f g |
    %{77%} e4 g a g e2 r4 c' |
    %{78%} \time 3/2 s1*0 c4 a c c c a |
    %{79%} c4 c a2 a |
    %{80%} \time 4/2 g\longa*1/2
  }
>>

tenIIVoice = \transpose c g, <<
  \tenIIArt
  \relative c'
  {
    %{01%} c2. d4 e2 |
    %{02%} g2. f4 e2 |
    %{03%} R1. |
    %{04%} R1. |
    %{05%} \time 4/2 r2 f1 c2 |
    %{06%} c8([ d e f] g4. f8 e4. d8 c4) c |
    %{07%} g2 g'2. g4 g2 |
    %{08%} r1 r2 r4 b, |
    %{09%} a d g, b d d d2 |
    %{10%} \time 3/2 g2. f4 e2 |
    %{11%} c2. d4 e2 |
    %{12%} R1. |
    %{13%} R1. |
    %{14%} \time 4/2 r2 r4 e4 a2 f4 d |
    %{15%} g g e2 r4 c f2 |
    %{16%} d4 b d d c a c c |
    %{17%} g2 r4 d' g2 e4 c |
    %{18%} d d c2 r1 |
    %{19%} r4 g' e8([ d c b] a4) b c2 |
    %{20%} r4 g' e8([ d c b] a4) b c g' |
    %{21%} a4 g g2 r4 d g8([ f e d] |
    %{22%} c4) d g, g c f, g2 |
    %{23%} \time 3/2 c2. d4 e2 |
    %{24%} g2. f4 e2 |
    %{25%} R1. |
    %{26%} R1. |
    %{27%} \time 4/2 e1 c2 c |
    %{28%} f8([ e f d] e[ d e c] d4) e d d |
    %{29%} c2 r4 e d e d8([ c d e] |
    %{30%} f4) f e4.( f8 d4 c d) d |
    %{31%} c2 e8([ d e c] d4) e d d |
    %{32%} \time 3/2 g,1 r2 |
    %{33%} r1 r2 |
    %{34%} r2 r c |
    %{35%} b2. a4 b2 |
    %{36%} c1 a2 |
    %{37%} g1 g2 |
    %{38%} c2. b4 a2 |
    %{39%} e'1 e2 |
    %{40%} a,1 a'2 |
    %{41%} gis2. fis4 gis2 |
    %{42%} a1 f2 |
    %{43%} e1. |
    %{44%} R1. |
    %{45%} \time 4/2 r4 a, d cis d a d cis |
    %{46%} d a d b c g c b |
    %{47%} \time 2/2 s1*0 c4 c d2 |
    %{48%} \time 3/2 g2. f4 e2 |
    %{49%} c2. d4 e2 |
    %{50%} R1. |
    %{51%} R1. |
    %{52%} c2 e g |
    %{53%} c,1 c2 |
    %{54%} c2 g g |
    %{55%} \time 4/2 g2 c4 c f2 e |
    %{56%} r1 e4( d c d |
    %{57%} e d e f g2) g |
    %{58%} g1 e4( d c d |
    %{59%} e d c b a2) a |
    %{60%} a1 r1 |
    %{61%} f'4 g a g f2 d |
    %{62%} f4 g a f e1 |
    %{63%} d g,2 g |
    %{64%} g1 d'4( c b c |
    %{65%} d c b a g2) g |
    %{66%} g1 r1 |
    %{67%} e'4 f g f e2 c |
    %{68%} e4 f g f e2 c |
    %{69%} r2 r4 e c d e2 |
    %{70%} r2 r4 g g e f d |
    %{71%} c2 r4 d g e d2 |
    %{72%} r2 r4 e c d e e |
    %{73%} a g e2 r r4 a |
    %{74%} a4 g e fis g4.( f8 e4 d8[ c] |
    %{75%} b[ a] g4) r2 r4 c a b |
    %{76%} c g' a g e2 r4 g |
    %{77%} g e f d c2 r4 c |
    %{78%} \time 3/2 s1*0 f2 e f |
    %{79%} c2 c1 ~ |
    %{80%} \time 4/2 c\longa*1/2
  }
>>

basVoice = \transpose c g, <<
  \basArt
  \relative c'
  {
    %{01%} R1. |
    %{02%} R1. |
    %{03%} c2. b4 a2 |
    %{04%} g2. d'4 c2 |
    %{05%} \time 4/2 f,\breve |
    %{06%} c1 c |
    %{07%} c g' |
    %{08%} r2 r4 b a d g,2 |
    %{09%} r2 r4 g d d g2 |
    %{10%} \time 3/2 R1. |
    %{11%} R1. |
    %{12%} c2. d4 e2 |
    %{13%} f2. d4 c2|
    %{14%} \time 4/2 c,1 d1( |
    %{15%} e) f |
    %{16%} g a |
    %{17%} b c |
    %{18%} g2 c a4 f a a |
    %{19%} g4 g c8([ b a g] f4) g c,2 |
    %{20%} r4 g' c8([ b a g] f4) g c,2 |
    %{21%} r4 g' g'8([ f e d] c4) d g, g |
    %{22%} a4 f e e f d c2 |
    %{23%} \time 3/2 R1. |
    %{24%} R1. |
    %{25%} c'2. b4 a2 |
    %{26%} g2. d'4 c2 |
    %{27%} \time 4/2 c2 c,1 c2 |
    %{28%} R\breve |
    %{29%} r1 r4 c g' g |
    %{30%} f8([ e f g] a[ g a f] g4) a g g |
    %{31%} c,1 r1 |
    %{32%} \time 3/2 r2 r c' |
    %{33%} b2. a4 b2 |
    %{34%} c1 a2 |
    %{35%} g1. |
    %{36%} r2 r c |
    %{37%} b2. a4 b2 |
    %{38%} a1 f2 |
    %{39%} e1. |
    %{40%} R1. |
    %{41%} R1. |
    %{42%} r2 r d' |
    %{43%} cis2. b4 cis2 |
    %{44%} d1 bes2 |
    %{45%} \time 4/2 a2 r4 a d cis d a |
    %{46%} d cis d g, c b c g |
    %{47%} \time 2/2 s1*0 c4 c, g'2 |
    %{48%} \time 3/2 R1. |
    %{49%} R1. |
    %{50%} c2. d4 e2 |
    %{51%} f2. d4 c2 |
    %{52%} R1. |
    %{53%} R1. |
    %{54%} c,2 e g |
    %{55%} \time 4/2 c,2 c r c |
    %{56%} f e c1 ~ |
    %{57%} c2 c c1 ~ |
    %{58%} c c'4( b a b |
    %{59%} c4 b a g f2.) e4 |
    %{60%} d8([ e f g] a2) d4 e f e |
    %{61%} d2 a d4 e f e |
    %{62%} d1 a |
    %{63%} r2 d2.( c4 b c |
    %{64%} d4 c b a g2) g |
    %{65%} g1 g4( f e f |
    %{66%} g f e d c2) c |
    %{67%} c1 c'4 d e d |
    %{68%} c2 g c4 d e f |
    %{69%} g2 g r2 r4 c, |
    %{70%} a b c2 r r4 g |
    %{71%} e f g g g c, g'2 |
    %{72%} r2 r4 c, f d a' a |
    %{73%} f g a2 r r4 a |
    %{74%} d b c a g2 r4 d |
    %{75%} g e f d c2 r |
    %{76%} r4 c' a b c2 r4 g |
    %{77%} c c, f g c,1 |
    %{78%} \time 3/2 s1*0 r2 c f |
    %{79%} e2 f f |
    %{80%} \time 4/2 c\longa*1/2
  }
>>
