import React from 'react';
import {Composition} from 'remotion';
import {Ledger} from './Ledger';
// Test T4c: Remotion motion graphics (neutral). 16:9 and 9:16 from one component.
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Ledger169" component={Ledger} durationInFrames={150} fps={30} width={1920} height={1080} />
    <Composition id="Ledger916" component={Ledger} durationInFrames={150} fps={30} width={1080} height={1920} />
  </>
);
