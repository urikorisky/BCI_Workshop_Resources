import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';
import workshopConfig from './workshop.config.json';

const githubOrg = workshopConfig.githubOrg || 'urikorisky';
const resourcesRepo = workshopConfig.resourcesRepo || 'BCI_Workshop_Resources';
const hubRepo = workshopConfig.hubRepo || 'BCI_Workshop_Hub';
const defaultLocale = workshopConfig.defaultLocale === 'en' ? 'en' : 'he';

const titleSuffix =
  workshopConfig.cohortLabel && workshopConfig.cohortLabel !== 'Evergreen Template'
    ? ` (${workshopConfig.cohortLabel})`
    : '';
const siteTitle = `${workshopConfig.workshopTitle}${titleSuffix}`;
const siteTagline =
  workshopConfig.institutionName && workshopConfig.institutionName !== 'Your Institution'
    ? `${workshopConfig.workshopTitle} — ${workshopConfig.institutionName}`
    : 'Brain-Computer Interface (BCI) Hands-On Workshop';

const scripts: Config['scripts'] = workshopConfig.features?.cloudflareBeaconToken
  ? [
      {
        src: 'https://static.cloudflareinsights.com/beacon.min.js',
        type: 'module',
        'data-cf-beacon': JSON.stringify({
          token: workshopConfig.features.cloudflareBeaconToken,
        }),
      },
    ]
  : [];

const config: Config = {
  title: siteTitle,
  tagline: siteTagline,
  url: `https://${githubOrg}.github.io`,
  baseUrl: `/${resourcesRepo}/`,
  organizationName: githubOrg,
  projectName: resourcesRepo,
  trailingSlash: false,

  onBrokenLinks: 'warn',
  markdown: {
    hooks: {
      onBrokenMarkdownLinks: 'warn',
    },
  },

  customFields: {
    githubOrg,
    resourcesRepo,
    hubRepo,
    ecgSensor: workshopConfig.hardware?.ecgSensor ?? 'ad8232',
    aiTutorEnabled: Boolean(workshopConfig.features?.aiTutorEnabled),
    tutorEndpoint: workshopConfig.features?.tutorEndpoint ?? '',
    institutionName: workshopConfig.institutionName ?? '',
    institutionNameHe: workshopConfig.institutionNameHe ?? '',
    cohortLabel: workshopConfig.cohortLabel ?? '',
  },

  scripts,

  i18n: {
    defaultLocale,
    locales: ['he', 'en'],
    localeConfigs: {
      he: {
        label: 'עברית',
        direction: 'rtl',
        htmlLang: 'he',
      },
      en: {
        label: 'English',
        direction: 'ltr',
        htmlLang: 'en',
      },
    },
  },

  presets: [
    [
      'classic',
      {
        docs: {
          path: 'he',
          routeBasePath: '/',
          sidebarPath: './sidebars.ts',
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    colorMode: {
      defaultMode: 'dark',
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: siteTitle,
      items: [
        {
          type: 'localeDropdown',
          position: 'right',
        },
        {
          href: `https://github.com/${githubOrg}/${resourcesRepo}`,
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      copyright: siteTagline,
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
