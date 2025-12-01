'use client';

import type { Locales } from '@/types/locale';

import SillogicApp from '@/sillogic/App';

interface ClientRouterProps {
  locale: Locales;
}

const ClientRouter = ({ locale }: ClientRouterProps) => {
  return <SillogicApp />;
};

ClientRouter.displayName = 'ClientRouter';

export default ClientRouter;
