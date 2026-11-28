import React from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { t } from '../i18n';

interface OfflineBannerProps {
  visible: boolean;
}

export const OfflineBanner: React.FC<OfflineBannerProps> = ({ visible }) => {
  if (!visible) return null;

  return (
    <View style={styles.banner}>
      <Text style={styles.bannerText}>⚡ {t('offline_notice')}</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  banner: {
    backgroundColor: '#ff9800',
    paddingVertical: 6,
    paddingHorizontal: 12,
    alignItems: 'center',
    justifyContent: 'center',
  },
  bannerText: {
    color: '#212121',
    fontSize: 11,
    fontWeight: 'bold',
  },
});
