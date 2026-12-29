%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%         This file is part of the edition www.nun-singet-und-seid-froh.info            %
% This file as well as the music or data represented in it is within the public domain. %
%      If you think that this file violates your copyright or other rights of you,      %
%               please contact us at mail@nun-singet-und-seid-froh.info                 %
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% based on templates/SSATTB/SSATTB/modern/voices.ily

% common settings of all voices
\version "2.24.0"
global = {
  \key c \major
  \time 4/4 
  \partial 4 
}

% articulation, dynamics, fermata and breathing marks
sopIArt = { }

sopIIArt = { }

altArt = { }

tenIArt = { }

tenIIArt = { }

basArt = { }


% the tunes
sopIVoice = <<
  \sopIArt
  \relative c''
    {    
    }
>>

sopIIVoice = <<
  \sopIIArt
  \relative c''
    {  
    }
>>

altVoice = <<
  \altArt
  \relative c'
    {
    }
>>

tenIVoice = <<
  \tenIArt
  \relative c'
    {  
    }
>>    

tenIIVoice = <<
  \tenIIArt
  \relative c'
    {  
    }
>>

basVoice = <<
  \basArt
  \relative c
    {     
    }
>>
 
