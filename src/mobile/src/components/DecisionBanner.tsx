import React from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { ActionRecommendation, WorkingWindow } from '../types';
import { t } from '../i18n';

interface DecisionBannerProps {
  action: ActionRecommendation;
  window: WorkingWindow | null;
  explanation: string;
}

export const DecisionBanner: React.FC<DecisionBannerProps> = ({ action, window, explanation }) => {
  const getBannerStyle = () => {
    switch (action) {
      case 'GO':
        return styles.go;
      case 'DELAY':
        return styles.delay;
      case 'NO_GO':
      default:
        return styles.noGo;
    }
  };

  const getActionLabel = () => {
    switch (action) {
      case 'GO':
        return t('status_go');
      case 'DELAY':
        return t('status_delay');
      case 'NO_GO':
      default:
        return t('status_no_go');
    }
  };

  return (
    <View style={[styles.container, getBannerStyle()]}>
      <View style={styles.statusRow}>
        <Text style={styles.actionText}>{getActionLabel()}</Text>
        {window && (
          <Text style={styles.windowBadge}>
            Window: {window.start_time.slice(11, 16)} - {window.end_time.slice(11, 16)} ({window.duration_hours}h)
          </Text>
        )}
      </View>
      <Text style={styles.explanationText}>{explanation}</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    borderRadius: 10,
    padding: 16,
    marginVertical: 12,
  },
  go: {
    backgroundColor: '#2e7d32',
  },
  delay: {
    backgroundColor: '#f57c00',
  },
  noGo: {
    backgroundColor: '#c62828',
  },
  statusRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 8,
  },
  actionText: {
    fontSize: 22,
    fontWeight: '900',
    color: '#ffffff',
    letterSpacing: 1,
  },
  windowBadge: {
    fontSize: 12,
    fontWeight: '600',
    color: '#ffffff',
    backgroundColor: 'rgba(0, 0, 0, 0.25)',
    paddingHorizontal: 8,
    paddingVertical: 4,
    borderRadius: 6,
  },
  explanationText: {
    fontSize: 14,
    color: '#f5f5f5',
    lineHeight: 20,
  },
});
