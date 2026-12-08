import typescript from '@rollup/plugin-typescript';
import { nodeResolve } from '@rollup/plugin-node-resolve';

export default [
  {
    input: 'src/climate-scheduler-card.ts',
    output: {
      file: 'custom_components/climate_manager/frontend/climate-manager-card.js',
      format: 'es',
      sourcemap: true
    },
    plugins: [
      nodeResolve(),
      typescript({
        tsconfig: './tsconfig.json',
        declaration: false,
        sourceMap: true
      })
    ]
  },
  {
    input: 'src/keyframe-timeline.ts',
    output: {
      file: 'custom_components/climate_manager/frontend/keyframe-timeline.js',
      format: 'es',
      sourcemap: true
    },
    plugins: [
      nodeResolve(),
      typescript({
        tsconfig: './tsconfig.json',
        declaration: false,
        sourceMap: true
      })
    ]
  },
  {
    input: 'src/panel.ts',
    output: {
      file: 'custom_components/climate_manager/frontend/panel.js',
      format: 'es',
      sourcemap: true
    },
    plugins: [
      nodeResolve(),
      typescript({
        tsconfig: './tsconfig.json',
        declaration: false,
        sourceMap: true
      })
    ]
  },
  {
    input: 'src/climate-dialog.ts',
    output: {
      file: 'custom_components/climate_manager/frontend/climate-dialog.js',
      format: 'es',
      sourcemap: true
    },
    plugins: [
      nodeResolve(),
      typescript({
        tsconfig: './tsconfig.json',
        declaration: false,
        sourceMap: true
      })
    ]
  }
];
