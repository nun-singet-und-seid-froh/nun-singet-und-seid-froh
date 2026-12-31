%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%         This file is part of the edition www.nun-singet-und-seid-froh.info            %
% This file as well as the music or data represented in it is within the public domain. %
%      If you think that this file violates your copyright or other rights of you,      %
%               please contact us at mail@nun-singet-und-seid-froh.info                 %
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% based on templates/SSATB/SSATB/mensural/voices.ily

global = {
  \key c \major
  \time 4/2
  \autoBeamOff
}

sopIIncipit = {
  \clef "mensural-c1"
  \key c \major
  \time 4/2
}

sopIIIncipit = {
  \clef "mensural-c1"
  \key c \major
  \time 4/2
}

altIncipit = {
  \clef "mensural-c3"
  \key c \major
  \time 4/2
}

tenIncipit = {
  \clef "mensural-c4"
  \key c \major
  \time 4/2
}

basIncipit = {
  \clef "mensural-f"
  \key c \major
  \time 4/2
}

sopIArt = { }

sopIIArt = { }

altArt = { }

tenArt = { }

basArt = { }

sopIVoice = <<
  \sopIArt
  \relative c'
  {
  }
>>

sopIIVoice = <<
  \sopIIArt
  \relative c'
  {
  }
>>

altVoice = <<
  \altArt
  \relative c'
  {
  }
>>

tenVoice = <<
  \tenArt
  \relative c'
  {
  }
>>

basVoice = <<
  \basArt
  \relative c'
  {
  }
>>

